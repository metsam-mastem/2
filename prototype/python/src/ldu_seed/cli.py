from __future__ import annotations

import argparse
import getpass
import json
import os
import platform
import sys
from pathlib import Path

from . import __version__
from .audit import AuditError, read_events, sign_audit_checkpoint, verify_audit
from .contracts import ContractError
from .entities import create_entity, entity_files, export_entity, find_entity, import_entity
from .identity import create_owner_key
from .package import PackageError, inspect_package, pack_package, verify_package
from .signing import sign_entity, verify_entity
from .workspace import WorkspaceError, init_workspace, load_config, workspace_path


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="ldu", description="LDU Seed — local entity bootstrap prototype")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    commands = parser.add_subparsers(dest="command", required=True)

    doctor = commands.add_parser("doctor", help="check local prototype prerequisites")
    doctor.set_defaults(action="doctor")

    init = commands.add_parser("init", help="initialize a local LDU workspace")
    init.add_argument("--name", required=True)
    init.set_defaults(action="init")

    package = commands.add_parser("package", help="pack, inspect and verify Entity DNA packages")
    package_commands = package.add_subparsers(dest="package_command", required=True)
    pack = package_commands.add_parser("pack", help="create a deterministic, unsigned Entity DNA archive")
    pack.add_argument("--manifest", required=True, type=Path)
    pack.add_argument("--artifacts", required=True, type=Path)
    pack.add_argument("--out", required=True, type=Path)
    pack.set_defaults(action="package-pack")
    inspect = package_commands.add_parser("inspect", help="inspect package metadata without extracting")
    inspect.add_argument("archive", type=Path)
    inspect.set_defaults(action="package-inspect")
    package_verify = package_commands.add_parser("verify", help="verify archive inventory and artifact digests")
    package_verify.add_argument("archive", type=Path)
    package_verify.set_defaults(action="package-verify")

    audit = commands.add_parser("audit", help="inspect and verify local audit history")
    audit_commands = audit.add_subparsers(dest="audit_command", required=True)
    audit_commands.add_parser("list", help="list local audit events").set_defaults(action="audit-list")
    audit_commands.add_parser("verify", help="verify audit chain and owner checkpoint").set_defaults(action="audit-verify")
    audit_commands.add_parser("sign", help="sign the current audit head").set_defaults(action="audit-sign")

    entity = commands.add_parser("entity", help="manage local entity descriptors")
    entity_commands = entity.add_subparsers(dest="entity_command", required=True)

    create = entity_commands.add_parser("create", help="create a new local entity")
    create.add_argument("--name", required=True)
    create.add_argument("--capability", action="append", default=[])
    create.set_defaults(action="entity-create")

    entity_commands.add_parser("list", help="list local entities").set_defaults(action="entity-list")

    show = entity_commands.add_parser("show", help="inspect an entity")
    show.add_argument("entity_id")
    show.set_defaults(action="entity-show")

    export = entity_commands.add_parser("export", help="export a public descriptor bundle")
    export.add_argument("entity_id")
    export.add_argument("--out", required=True, type=Path)
    export.set_defaults(action="entity-export")

    imp = entity_commands.add_parser("import", help="import an untrusted public descriptor")
    imp.add_argument("bundle", type=Path)
    imp.set_defaults(action="entity-import")

    sign = entity_commands.add_parser("sign", help="sign a local entity manifest")
    sign.add_argument("entity_id")
    sign.set_defaults(action="entity-sign")

    verify = entity_commands.add_parser("verify", help="verify a local entity manifest signature")
    verify.add_argument("entity_id")
    verify.set_defaults(action="entity-verify")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        if args.action == "package-pack":
            output = pack_package(args.manifest, args.artifacts, args.out)
            print(f"Created unsigned Entity DNA package: {output}")
            print("Integrity only; package signature and signer trust are not provided.")
            return 0
        if args.action == "package-inspect":
            print(json.dumps(inspect_package(args.archive), indent=2))
            return 0
        if args.action == "package-verify":
            print(json.dumps(verify_package(args.archive), indent=2))
            return 0
        if args.action == "doctor":
            print(f"LDU Seed {__version__} | Python {platform.python_version()}")
            try:
                config = load_config()
                key_exists = (workspace_path() / "keys" / "owner-ed25519.pem").is_file()
                print(f"Workspace: {config['workspace_name']} ({workspace_path()})")
                print(f"Owner key: {'present' if key_exists else 'MISSING'}")
                print(f"Entities: {len(entity_files())}")
            except WorkspaceError as exc:
                print(f"Workspace: not initialized ({exc})")
            return 0
        if args.action == "init":
            passphrase = os.environ.get("LDU_OWNER_KEY_PASSWORD")
            if not passphrase:
                passphrase = getpass.getpass("Create owner-key passphrase (min 12 chars): ")
                confirmation = getpass.getpass("Confirm passphrase: ")
                if passphrase != confirmation:
                    raise ValueError("Passphrases do not match.")
            if len(passphrase) < 12:
                raise ValueError("Owner-key passphrase must contain at least 12 characters.")
            root = init_workspace(args.name)
            key_id = create_owner_key(root / "keys", passphrase)
            config = load_config()
            config["owner_key_id"] = key_id
            (root / "workspace.json").write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8")
            print(f"Initialized: {root}")
            print(f"Owner key ID: {key_id}")
            print("Private key is encrypted at rest and never exported. Back it up securely.")
            return 0
        if args.action == "audit-list":
            for event in read_events():
                print(json.dumps(event, ensure_ascii=False))
            return 0
        if args.action == "audit-verify":
            print(json.dumps(verify_audit(), indent=2))
            return 0
        if args.action == "audit-sign":
            passphrase = os.environ.get("LDU_OWNER_KEY_PASSWORD") or getpass.getpass("Owner-key passphrase: ")
            checkpoint = sign_audit_checkpoint(passphrase)
            print(f"Signed audit checkpoint: {checkpoint}")
            return 0
        if args.action == "entity-create":
            manifest = create_entity(args.name, args.capability)
            print(json.dumps(manifest, indent=2, ensure_ascii=False))
            return 0
        if args.action == "entity-list":
            for path in entity_files():
                item = json.loads(path.read_text(encoding="utf-8"))
                print(f"{item['entity_id']}  |  {item['display_name']}")
            return 0
        if args.action == "entity-show":
            manifest, _ = find_entity(args.entity_id)
            print(json.dumps(manifest, indent=2, ensure_ascii=False))
            return 0
        if args.action == "entity-export":
            output = export_entity(args.entity_id, args.out)
            print(f"Exported unsigned public descriptor: {output}")
            return 0
        if args.action == "entity-import":
            manifest = import_entity(args.bundle)
            print(f"Imported untrusted descriptor: {manifest['entity_id']}")
            return 0
        if args.action == "entity-sign":
            passphrase = os.environ.get("LDU_OWNER_KEY_PASSWORD") or getpass.getpass("Owner-key passphrase: ")
            sidecar = sign_entity(args.entity_id, passphrase)
            print(f"Signed manifest: {sidecar}")
            return 0
        if args.action == "entity-verify":
            verify_entity(args.entity_id)
            print("Manifest signature: VALID")
            return 0
    except (WorkspaceError, ContractError, AuditError, PackageError, FileNotFoundError, FileExistsError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
