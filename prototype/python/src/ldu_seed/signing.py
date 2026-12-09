from __future__ import annotations

import base64
import hashlib
import json
from pathlib import Path
from typing import Any

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import serialization

from .audit import append_event
from .contracts import validate_entity
from .entities import find_entity
from .identity import key_id_from_public_key
from .workspace import load_config, workspace_path


class SignatureError(ValueError):
    pass


def signature_path(entity_path: Path, cwd: Path | None = None) -> Path:
    return workspace_path(cwd) / "signatures" / f"{entity_path.stem}.sig.json"


def sign_entity(entity_id: str, passphrase: str, cwd: Path | None = None) -> Path:
    config = load_config(cwd)
    manifest, manifest_path = find_entity(entity_id, cwd)
    validate_entity(manifest)
    private_path = workspace_path(cwd) / "keys" / "owner-ed25519.pem"
    private_key = serialization.load_pem_private_key(
        private_path.read_bytes(),
        password=passphrase.encode("utf-8")
    )
    public_key = private_key.public_key()
    signer_key_id = key_id_from_public_key(public_key)
    if signer_key_id != config.get("owner_key_id") or manifest.get("owner_key_id") != signer_key_id:
        raise SignatureError("Owner key does not match the workspace and entity owner.")
    raw_manifest = manifest_path.read_bytes()
    signature = private_key.sign(raw_manifest)
    record: dict[str, Any] = {
        "spec": "ldu.manifest-signature/v0.1",
        "entity_id": entity_id,
        "signer_key_id": signer_key_id,
        "manifest_sha256": hashlib.sha256(raw_manifest).hexdigest(),
        "signature_b64": base64.b64encode(signature).decode("ascii"),
        "signed_bytes": "exact-manifest-file-bytes"
    }
    target = signature_path(manifest_path, cwd)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    append_event("entity.signed", "succeeded", entity_id, {"signer_key_id": signer_key_id}, cwd)
    return target


def verify_entity(entity_id: str, cwd: Path | None = None) -> bool:
    config = load_config(cwd)
    manifest, manifest_path = find_entity(entity_id, cwd)
    validate_entity(manifest)
    public_path = workspace_path(cwd) / "keys" / "owner-ed25519.pub.pem"
    public_key = serialization.load_pem_public_key(public_path.read_bytes())
    signer_key_id = key_id_from_public_key(public_key)
    if signer_key_id != config.get("owner_key_id") or manifest.get("owner_key_id") != signer_key_id:
        raise SignatureError("Public key does not match the workspace and entity owner.")
    sidecar = signature_path(manifest_path, cwd)
    if not sidecar.is_file():
        raise SignatureError("No detached manifest signature found.")
    record = json.loads(sidecar.read_text(encoding="utf-8"))
    if record.get("spec") != "ldu.manifest-signature/v0.1":
        raise SignatureError("Unsupported signature record.")
    if record.get("entity_id") != entity_id or record.get("signer_key_id") != signer_key_id:
        raise SignatureError("Signature record identity mismatch.")
    raw_manifest = manifest_path.read_bytes()
    digest = hashlib.sha256(raw_manifest).hexdigest()
    if digest != record.get("manifest_sha256"):
        raise SignatureError("Manifest digest mismatch.")
    try:
        signature = base64.b64decode(record["signature_b64"], validate=True)
        public_key.verify(signature, raw_manifest)
    except (InvalidSignature, ValueError, KeyError) as exc:
        raise SignatureError("Manifest signature verification failed.") from exc
    return True
