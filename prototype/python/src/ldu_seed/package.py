from __future__ import annotations

import hashlib
import json
import os
import stat
import zipfile
from pathlib import Path, PurePosixPath
from typing import Any

from jsonschema import FormatChecker, validate

from .contracts import find_repo_root

MAX_FILES = 512
MAX_FILE_BYTES = 256 * 1024 * 1024
MAX_TOTAL_BYTES = 512 * 1024 * 1024
MAX_COMPRESSION_RATIO = 1000
PACKAGE_MANIFEST = "package.json"


class PackageError(ValueError):
    pass


def _load_manifest(path: Path) -> dict[str, Any]:
    manifest = json.loads(path.read_text(encoding="utf-8"))
    schema_path = find_repo_root() / "schemas" / "v0.1" / "entity-package-manifest.schema.json"
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    try:
        validate(manifest, schema, format_checker=FormatChecker())
    except Exception as exc:
        raise PackageError(f"Invalid Entity DNA package manifest: {exc}") from exc
    return manifest


def _safe_archive_path(value: str, allow_manifest: bool = False) -> str:
    if not isinstance(value, str) or not value or "\\" in value:
        raise PackageError("Archive paths must be non-empty POSIX relative paths.")
    path = PurePosixPath(value)
    if path.is_absolute() or any(part in ("", ".", "..") for part in path.parts):
        raise PackageError(f"Unsafe archive path: {value}")
    normalized = path.as_posix()
    if normalized != value or (normalized == PACKAGE_MANIFEST and not allow_manifest):
        raise PackageError(f"Non-canonical or reserved archive path: {value}")
    return normalized


def _inventory(manifest: dict[str, Any]) -> dict[str, dict[str, Any]]:
    result: dict[str, dict[str, Any]] = {}
    for component in manifest["components"]:
        path = _safe_archive_path(component["artifact_path"])
        if path in result:
            raise PackageError(f"Duplicate artifact path: {path}")
        result[path] = component
    if len(result) > MAX_FILES - 1:
        raise PackageError("Package contains too many artifacts.")
    return result


def pack_package(manifest_path: Path, artifacts_root: Path, output: Path) -> Path:
    manifest = _load_manifest(manifest_path)
    inventory = _inventory(manifest)
    root = artifacts_root.resolve(strict=True)
    if not root.is_dir():
        raise PackageError("Artifacts root must be a directory.")

    payloads: dict[str, bytes] = {}
    total = 0
    for archive_path, component in sorted(inventory.items()):
        source = root.joinpath(*PurePosixPath(archive_path).parts)
        if source.is_symlink() or not source.is_file():
            raise PackageError(f"Artifact must be a regular, non-symlink file: {archive_path}")
        resolved = source.resolve(strict=True)
        if root not in resolved.parents:
            raise PackageError(f"Artifact escapes the selected root: {archive_path}")
        size = source.stat().st_size
        if size > MAX_FILE_BYTES:
            raise PackageError(f"Artifact exceeds per-file size limit: {archive_path}")
        data = source.read_bytes()
        digest = hashlib.sha256(data).hexdigest()
        if len(data) != component["size_bytes"] or digest != component["sha256"]:
            raise PackageError(f"Artifact size or SHA-256 mismatch: {archive_path}")
        total += len(data)
        if total > MAX_TOTAL_BYTES:
            raise PackageError("Package exceeds total uncompressed size limit.")
        payloads[archive_path] = data

    output.parent.mkdir(parents=True, exist_ok=True)
    temp = output.with_name(output.name + ".tmp")
    try:
        with zipfile.ZipFile(temp, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9, strict_timestamps=True) as archive:
            entries = {PACKAGE_MANIFEST: (json.dumps(manifest, sort_keys=True, separators=(",", ":"), ensure_ascii=False) + "\n").encode("utf-8"), **payloads}
            for name, data in sorted(entries.items()):
                info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED
                info.create_system = 3
                info.external_attr = (stat.S_IFREG | 0o644) << 16
                info.flag_bits |= 0x800
                archive.writestr(info, data, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
        os.replace(temp, output)
    finally:
        if temp.exists():
            temp.unlink()
    return output


def _read_archive(path: Path) -> tuple[dict[str, Any], dict[str, bytes]]:
    if not zipfile.is_zipfile(path):
        raise PackageError("Input is not a ZIP Entity DNA archive.")
    payloads: dict[str, bytes] = {}
    total = 0
    with zipfile.ZipFile(path, "r") as archive:
        infos = archive.infolist()
        if not infos or len(infos) > MAX_FILES:
            raise PackageError("Archive entry count is outside allowed limits.")
        names: set[str] = set()
        for info in infos:
            name = _safe_archive_path(info.filename, allow_manifest=True)
            if name in names:
                raise PackageError(f"Duplicate archive entry: {name}")
            names.add(name)
            mode = (info.external_attr >> 16) & 0xFFFF
            if stat.S_ISLNK(mode) or info.is_dir():
                raise PackageError(f"Non-regular archive entry rejected: {name}")
            if info.file_size > MAX_FILE_BYTES:
                raise PackageError(f"Archive entry exceeds size limit: {name}")
            total += info.file_size
            if total > MAX_TOTAL_BYTES:
                raise PackageError("Archive exceeds total uncompressed size limit.")
            if info.compress_size == 0 and info.file_size > 0:
                raise PackageError(f"Invalid compressed size: {name}")
            if info.compress_size and info.file_size / info.compress_size > MAX_COMPRESSION_RATIO:
                raise PackageError(f"Suspicious compression ratio: {name}")
            payloads[name] = archive.read(info)
    if PACKAGE_MANIFEST not in payloads:
        raise PackageError("Archive has no package.json manifest.")
    try:
        manifest = json.loads(payloads.pop(PACKAGE_MANIFEST).decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise PackageError("Package manifest is not valid UTF-8 JSON.") from exc
    schema_path = find_repo_root() / "schemas" / "v0.1" / "entity-package-manifest.schema.json"
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    try:
        validate(manifest, schema, format_checker=FormatChecker())
    except Exception as exc:
        raise PackageError(f"Invalid package manifest: {exc}") from exc
    return manifest, payloads


def inspect_package(path: Path) -> dict[str, Any]:
    manifest, payloads = _read_archive(path)
    return {
        "package_id": manifest["package_id"],
        "entity_id": manifest["entity_id"],
        "export_profile": manifest["export_profile"],
        "component_count": len(manifest["components"]),
        "artifact_count": len(payloads),
        "memory_export": manifest["memory_export"]["mode"],
        "signature": "absent",
        "trust": "unsigned-untrusted",
        "installable": False
    }


def verify_package(path: Path) -> dict[str, Any]:
    manifest, payloads = _read_archive(path)
    expected = _inventory(manifest)
    if set(payloads) != set(expected):
        missing = sorted(set(expected) - set(payloads))
        extra = sorted(set(payloads) - set(expected))
        raise PackageError(f"Archive inventory mismatch; missing={missing}, extra={extra}")
    checked = 0
    for name, component in expected.items():
        data = payloads[name]
        if len(data) != component["size_bytes"] or hashlib.sha256(data).hexdigest() != component["sha256"]:
            raise PackageError(f"Artifact integrity failure: {name}")
        checked += 1
    return {
        "valid": True,
        "package_id": manifest["package_id"],
        "artifacts_verified": checked,
        "integrity": "sha256-valid",
        "signature": "absent",
        "signer_trust": "not-established",
        "authorization": "not-granted",
        "installable": False
    }
