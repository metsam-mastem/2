from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

WORKSPACE_DIR = ".ldu"


class WorkspaceError(RuntimeError):
    pass


def workspace_path(cwd: Path | None = None) -> Path:
    return (cwd or Path.cwd()) / WORKSPACE_DIR


def load_config(cwd: Path | None = None) -> dict[str, Any]:
    root = workspace_path(cwd)
    config_path = root / "workspace.json"
    if not config_path.is_file():
        raise WorkspaceError("No LDU workspace here. Run: ldu init --name <workspace>")
    return json.loads(config_path.read_text(encoding="utf-8"))


def init_workspace(name: str, cwd: Path | None = None) -> Path:
    root = workspace_path(cwd)
    if root.exists():
        raise WorkspaceError(f"Workspace already exists: {root}")
    slug = re.sub(r"[^a-z0-9-]+", "-", name.lower()).strip("-") or "local"
    root.mkdir(parents=True)
    (root / "keys").mkdir()
    (root / "entities").mkdir()
    (root / "exports").mkdir()
    config = {
        "spec": "ldu.workspace/v0.1",
        "workspace_name": name,
        "workspace_id": slug,
        "contract_version": "0.1.0"
    }
    (root / "workspace.json").write_text(
        json.dumps(config, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8"
    )
    return root
