from __future__ import annotations

import hashlib
import json
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from .audit import append_event
from .contracts import validate_entity
from .workspace import load_config, workspace_path


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def entity_files(cwd: Path | None = None) -> list[Path]:
    folder = workspace_path(cwd) / "entities"
    return sorted(folder.glob("*.json")) if folder.exists() else []


def create_entity(name: str, capabilities: list[str] | None = None, cwd: Path | None = None) -> dict[str, Any]:
    config = load_config(cwd)
    entity_uuid = str(uuid.uuid4())
    manifest = {
        "spec": "ldu.entity/v0.1",
        "entity_id": f"urn:ldu:entity:{config['workspace_id']}:{entity_uuid}",
        "display_name": name,
        "owner_key_id": config["owner_key_id"],
        "created_at": utc_now(),
        "brain_profiles": [{"kind": "deterministic-bootstrap", "runtime": "deterministic"}],
        "capabilities": sorted(set(capabilities or [])),
        "body_refs": [],
        "memory_policy": {"private_by_default": True, "shared_scopes": []},
        "network_policy": {"realm_join": "approval-required", "discoverable": False},
        "resource_profile": {"cpu_millicores": 100, "memory_mb": 64, "storage_mb": 16},
        "lineage": {"parent_entity_ids": [], "revision": 1}
    }
    validate_entity(manifest)
    target = workspace_path(cwd) / "entities" / f"{entity_uuid}.json"
    target.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    append_event("entity.created", "succeeded", manifest["entity_id"], {"display_name": name}, cwd)
    return manifest


def find_entity(entity_id: str, cwd: Path | None = None) -> tuple[dict[str, Any], Path]:
    for path in entity_files(cwd):
        manifest = json.loads(path.read_text(encoding="utf-8"))
        if manifest.get("entity_id") == entity_id:
            return manifest, path
    raise FileNotFoundError(f"Entity not found: {entity_id}")


def export_entity(entity_id: str, output: Path, cwd: Path | None = None) -> Path:
    manifest, _ = find_entity(entity_id, cwd)
    validate_entity(manifest)
    canonical = json.dumps(manifest, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    bundle = {
        "bundle_spec": "ldu.public-entity-descriptor/v0.1",
        "trust": "unsigned-public-descriptor",
        "manifest_sha256": hashlib.sha256(canonical).hexdigest(),
        "manifest": manifest
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(bundle, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    append_event("entity.exported", "succeeded", entity_id, {"bundle": output.name}, cwd)
    return output


def import_entity(source: Path, cwd: Path | None = None) -> dict[str, Any]:
    load_config(cwd)
    bundle = json.loads(source.read_text(encoding="utf-8"))
    if bundle.get("bundle_spec") != "ldu.public-entity-descriptor/v0.1":
        raise ValueError("Unsupported bundle specification.")
    manifest = bundle.get("manifest")
    if not isinstance(manifest, dict):
        raise ValueError("Bundle manifest must be an object.")
    validate_entity(manifest)
    canonical = json.dumps(manifest, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    actual_hash = hashlib.sha256(canonical).hexdigest()
    if actual_hash != bundle.get("manifest_sha256"):
        raise ValueError("Bundle integrity check failed.")
    target = workspace_path(cwd) / "entities" / f"imported-{actual_hash[:16]}.json"
    if target.exists():
        raise FileExistsError(f"Imported descriptor already exists: {target}")
    target.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    append_event("entity.imported", "succeeded", manifest["entity_id"], {}, cwd)
    return manifest
