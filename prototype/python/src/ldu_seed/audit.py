from __future__ import annotations

import base64
import hashlib
import json
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import serialization
from jsonschema import FormatChecker, validate

from .contracts import find_repo_root
from .identity import key_id_from_public_key
from .workspace import load_config, workspace_path


class AuditError(ValueError):
    pass


def _canonical(value: dict[str, Any]) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def _audit_dir(cwd: Path | None = None) -> Path:
    return workspace_path(cwd) / "audit"


def _events_path(cwd: Path | None = None) -> Path:
    return _audit_dir(cwd) / "events.jsonl"


def _checkpoint_path(cwd: Path | None = None) -> Path:
    return _audit_dir(cwd) / "checkpoint.json"


def _schema(name: str) -> dict[str, Any]:
    path = find_repo_root() / "schemas" / "v0.1" / name
    return json.loads(path.read_text(encoding="utf-8"))


def _validate_event(event: dict[str, Any]) -> None:
    validate(event, _schema("audit-event.schema.json"), format_checker=FormatChecker())


def _validate_checkpoint(record: dict[str, Any]) -> None:
    validate(record, _schema("audit-checkpoint.schema.json"), format_checker=FormatChecker())


def read_events(cwd: Path | None = None) -> list[dict[str, Any]]:
    path = _events_path(cwd)
    if not path.exists():
        return []
    events: list[dict[str, Any]] = []
    for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        try:
            events.append(json.loads(line))
        except json.JSONDecodeError as exc:
            raise AuditError(f"Invalid audit JSON at line {line_number}.") from exc
    return events


def append_event(event_type: str, outcome: str, subject_ref: str, details: dict[str, Any] | None = None, cwd: Path | None = None) -> dict[str, Any]:
    config = load_config(cwd)
    current = verify_audit(cwd)
    events = read_events(cwd)
    sequence = len(events) + 1
    event: dict[str, Any] = {
        "spec": "ldu.audit/v0.1",
        "event_id": f"event:{uuid.uuid4()}",
        "occurred_at": datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z"),
        "actor_id": config["owner_key_id"],
        "event_type": event_type,
        "outcome": outcome,
        "subject_ref": subject_ref,
        "sequence": sequence
    }
    if events:
        event["previous_event_hash"] = events[-1]["event_hash"]
    if details:
        event["details"] = details
    event["event_hash"] = hashlib.sha256(_canonical(event)).hexdigest()
    _validate_event(event)
    path = _events_path(cwd)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as stream:
        stream.write(json.dumps(event, ensure_ascii=False, separators=(",", ":")) + "\n")
    return event


def verify_audit(cwd: Path | None = None, require_signed_checkpoint: bool = False) -> dict[str, Any]:
    events = read_events(cwd)
    previous_hash: str | None = None
    for expected_sequence, event in enumerate(events, start=1):
        _validate_event(event)
        if event["sequence"] != expected_sequence:
            raise AuditError(f"Audit sequence mismatch at event {expected_sequence}.")
        if event.get("previous_event_hash") != previous_hash:
            raise AuditError(f"Audit chain link mismatch at event {expected_sequence}.")
        unsigned = {key: value for key, value in event.items() if key != "event_hash"}
        expected_hash = hashlib.sha256(_canonical(unsigned)).hexdigest()
        if event["event_hash"] != expected_hash:
            raise AuditError(f"Audit event hash mismatch at event {expected_sequence}.")
        previous_hash = event["event_hash"]

    result = {"valid": True, "event_count": len(events), "head_hash": previous_hash, "signed_checkpoint": False, "checkpoint_covers_latest": False}
    checkpoint_path = _checkpoint_path(cwd)
    if not checkpoint_path.exists():
        if require_signed_checkpoint and events:
            raise AuditError("No signed audit checkpoint exists.")
        return result

    record = json.loads(checkpoint_path.read_text(encoding="utf-8"))
    _validate_checkpoint(record)
    sequence = record["sequence"]
    if sequence > len(events) or sequence < 1:
        raise AuditError("Audit checkpoint sequence is outside the event log.")
    if events[sequence - 1]["event_hash"] != record["head_hash"]:
        raise AuditError("Audit checkpoint head hash does not match the event log.")
    config = load_config(cwd)
    public_path = workspace_path(cwd) / "keys" / "owner-ed25519.pub.pem"
    public_key = serialization.load_pem_public_key(public_path.read_bytes())
    key_id = key_id_from_public_key(public_key)
    if key_id != config.get("owner_key_id") or key_id != record["signer_key_id"]:
        raise AuditError("Audit checkpoint signer is not the local workspace owner.")
    signed_bytes = _canonical({"sequence": sequence, "head_hash": record["head_hash"]})
    try:
        public_key.verify(base64.b64decode(record["signature_b64"], validate=True), signed_bytes)
    except (InvalidSignature, ValueError) as exc:
        raise AuditError("Audit checkpoint signature is invalid.") from exc
    result["signed_checkpoint"] = True
    result["checkpoint_covers_latest"] = sequence == len(events)
    return result


def sign_audit_checkpoint(passphrase: str, cwd: Path | None = None) -> Path:
    config = load_config(cwd)
    state = verify_audit(cwd)
    if state["event_count"] == 0 or not state["head_hash"]:
        raise AuditError("Cannot sign an empty audit log.")
    private_path = workspace_path(cwd) / "keys" / "owner-ed25519.pem"
    private_key = serialization.load_pem_private_key(private_path.read_bytes(), password=passphrase.encode("utf-8"))
    key_id = key_id_from_public_key(private_key.public_key())
    if key_id != config.get("owner_key_id"):
        raise AuditError("Owner private key does not match this workspace.")
    sequence = state["event_count"]
    head_hash = state["head_hash"]
    signed_bytes = _canonical({"sequence": sequence, "head_hash": head_hash})
    record = {
        "spec": "ldu.audit-checkpoint/v0.1",
        "signer_key_id": key_id,
        "sequence": sequence,
        "head_hash": head_hash,
        "signature_b64": base64.b64encode(private_key.sign(signed_bytes)).decode("ascii"),
        "signed_bytes": "canonical-json-v1"
    }
    _validate_checkpoint(record)
    path = _checkpoint_path(cwd)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    return path
