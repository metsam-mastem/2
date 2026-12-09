import json
from pathlib import Path

import pytest

from ldu_seed.audit import AuditError, sign_audit_checkpoint, verify_audit
from ldu_seed.entities import create_entity, export_entity, find_entity, import_entity
from ldu_seed.identity import create_owner_key
from ldu_seed.signing import SignatureError, sign_entity, verify_entity
from ldu_seed.workspace import init_workspace, load_config


def setup_workspace(path: Path, name: str = "Test Lab") -> Path:
    root = init_workspace(name, path)
    key_id = create_owner_key(root / "keys", "unit-test-passphrase-123")
    config = load_config(path)
    config["owner_key_id"] = key_id
    (root / "workspace.json").write_text(json.dumps(config), encoding="utf-8")
    assert (root / "keys" / "owner-ed25519.pem").read_bytes().startswith(b"-----BEGIN ENCRYPTED PRIVATE KEY-----")
    return root


def test_workspace_and_entity_create(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    setup_workspace(tmp_path)
    entity = create_entity("Volt", ["text.transform"])
    assert entity["display_name"] == "Volt"
    assert entity["memory_policy"]["private_by_default"] is True
    assert entity["capabilities"] == ["text.transform"]
    assert len(list((tmp_path / ".ldu" / "entities").glob("*.json"))) == 1


def test_export_import_integrity(tmp_path, monkeypatch):
    source = tmp_path / "source"
    target = tmp_path / "target"
    source.mkdir()
    target.mkdir()
    monkeypatch.chdir(source)
    setup_workspace(source, "Source Lab")
    entity = create_entity("Echo")
    bundle = export_entity(entity["entity_id"], source / "echo.ldu.json")
    monkeypatch.chdir(target)
    setup_workspace(target, "Target Lab")
    imported = import_entity(bundle)
    assert imported["entity_id"] == entity["entity_id"]


def test_tampered_export_rejected(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    setup_workspace(tmp_path)
    entity = create_entity("Volt")
    bundle_path = export_entity(entity["entity_id"], tmp_path / "volt.ldu.json")
    bundle = json.loads(bundle_path.read_text())
    bundle["manifest"]["display_name"] = "Tampered"
    bundle_path.write_text(json.dumps(bundle))
    with pytest.raises(ValueError, match="integrity"):
        import_entity(bundle_path)


def test_owner_key_not_overwritten(tmp_path):
    root = setup_workspace(tmp_path)
    with pytest.raises(FileExistsError, match="never implicit"):
        create_owner_key(root / "keys", "unit-test-passphrase-123")


def test_manifest_signature_and_tamper_detection(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    setup_workspace(tmp_path)
    entity = create_entity("Signed Volt")
    sign_entity(entity["entity_id"], "unit-test-passphrase-123")
    assert verify_entity(entity["entity_id"]) is True

    _, manifest_path = find_entity(entity["entity_id"])
    manifest = json.loads(manifest_path.read_text())
    manifest["display_name"] = "Changed after signing"
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
    with pytest.raises(SignatureError, match="digest mismatch"):
        verify_entity(entity["entity_id"])


def test_signature_refuses_non_owner_manifest(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    setup_workspace(tmp_path)
    entity = create_entity("Foreign Owner")
    _, manifest_path = find_entity(entity["entity_id"])
    manifest = json.loads(manifest_path.read_text())
    manifest["owner_key_id"] = "key:ed25519:000000000000000000000000"
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
    with pytest.raises(SignatureError, match="does not match"):
        sign_entity(entity["entity_id"], "unit-test-passphrase-123")


def test_audit_chain_and_signed_checkpoint(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    setup_workspace(tmp_path)
    entity = create_entity("Audited Volt")
    state = verify_audit()
    assert state["valid"] is True
    assert state["event_count"] == 1
    sign_audit_checkpoint("unit-test-passphrase-123")
    state = verify_audit(require_signed_checkpoint=True)
    assert state["signed_checkpoint"] is True
    assert state["checkpoint_covers_latest"] is True

    from ldu_seed.audit import append_event
    append_event("entity.verified", "succeeded", entity["entity_id"])
    state = verify_audit()
    assert state["signed_checkpoint"] is True
    assert state["checkpoint_covers_latest"] is False
    sign_audit_checkpoint("unit-test-passphrase-123")
    assert verify_audit(require_signed_checkpoint=True)["checkpoint_covers_latest"] is True


def test_audit_chain_tamper_rejected(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    setup_workspace(tmp_path)
    create_entity("Audit Tamper")
    log_path = tmp_path / ".ldu" / "audit" / "events.jsonl"
    event = json.loads(log_path.read_text().splitlines()[0])
    event["subject_ref"] = "urn:ldu:entity:tampered"
    log_path.write_text(json.dumps(event) + chr(10), encoding="utf-8")
    with pytest.raises(AuditError, match="hash mismatch"):
        verify_audit()


def test_entity_dna_package_pack_inspect_verify(tmp_path):
    import hashlib
    from ldu_seed.package import inspect_package, pack_package, verify_package

    repo = Path(__file__).resolve().parents[3]
    manifest_path = repo / "examples" / "v0.1" / "entity-dna-package.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    component = manifest["components"][0]
    artifacts = tmp_path / "artifacts"
    artifact = artifacts / component["artifact_path"]
    artifact.parent.mkdir(parents=True)
    data = b'{"capability":"text.transform"}\\n'
    artifact.write_bytes(data)
    component["size_bytes"] = len(data)
    component["sha256"] = hashlib.sha256(data).hexdigest()
    local_manifest = tmp_path / "package.json"
    local_manifest.write_text(json.dumps(manifest), encoding="utf-8")

    archive = tmp_path / "volt.ldudna"
    pack_package(local_manifest, artifacts, archive)
    assert inspect_package(archive)["installable"] is False
    result = verify_package(archive)
    assert result["valid"] is True
    assert result["artifacts_verified"] == 1

    tampered = tmp_path / "tampered.ldudna"
    import zipfile
    with zipfile.ZipFile(archive, "r") as source, zipfile.ZipFile(tampered, "w") as target:
        for item in source.infolist():
            content = source.read(item.filename)
            if item.filename == component["artifact_path"]:
                content += b"tampered"
            target.writestr(item.filename, content)
    from ldu_seed.package import PackageError
    with pytest.raises(PackageError, match="integrity failure"):
        verify_package(tampered)


def test_entity_dna_package_rejects_traversal(tmp_path):
    import pytest
    from ldu_seed.package import PackageError, _safe_archive_path

    with pytest.raises(PackageError, match="Unsafe archive path"):
        _safe_archive_path("artifacts/../../escape.txt")
