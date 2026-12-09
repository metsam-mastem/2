from __future__ import annotations

import hashlib
import os
from pathlib import Path

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey


def key_id_from_public_key(public_key) -> str:
    fingerprint = hashlib.sha256(
        public_key.public_bytes(
            encoding=serialization.Encoding.Raw,
            format=serialization.PublicFormat.Raw
        )
    ).hexdigest()[:24]
    return f"key:ed25519:{fingerprint}"


def create_owner_key(keys_dir: Path, passphrase: str) -> str:
    if not passphrase or len(passphrase) < 12:
        raise ValueError("Owner-key passphrase must contain at least 12 characters.")
    private_path = keys_dir / "owner-ed25519.pem"
    public_path = keys_dir / "owner-ed25519.pub.pem"
    if private_path.exists() or public_path.exists():
        raise FileExistsError("Owner key already exists; key replacement is never implicit.")

    private_key = Ed25519PrivateKey.generate()
    public_key = private_key.public_key()
    private_bytes = private_key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.BestAvailableEncryption(passphrase.encode("utf-8"))
    )
    public_bytes = public_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo
    )
    private_path.write_bytes(private_bytes)
    public_path.write_bytes(public_bytes)
    if os.name != "nt":
        os.chmod(private_path, 0o600)
    return key_id_from_public_key(public_key)
