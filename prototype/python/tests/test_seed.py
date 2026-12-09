import json
from pathlib import Path

import pytest

from ldu_seed.entities import create_entity, export_entity, import_entity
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

    _, manifest_path = __import__("ldu_seed.entities", fromlist=["find_entity"]).find_entity(entity["entity_id"])
    manifest = json.loads(manifest_path.read_text())
    manifest["display_name"] = "Changed after signing"
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
    with pytest.raises(SignatureError, match="digest mismatch"):
        verify_entity(entity["entity_id"])


def test_signature_refuses_non_owner_manifest(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    setup_workspace(tmp_path)
    entity = create_entity("Foreign Owner")
    _, manifest_path = __import__("ldu_seed.entities", fromlist=["find_entity"]).find_entity(entity["entity_id"])
    manifest = json.loads(manifest_path.read_text())
    manifest["owner_key_id"] = "key:ed25519:000000000000000000000000"
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
    with pytest.raises(SignatureError, match="does not match"):
        sign_entity(entity["entity_id"], "unit-test-passphrase-123")
