from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from jsonschema import FormatChecker, validate


class ContractError(ValueError):
    pass


def find_repo_root() -> Path:
    candidates = [Path.cwd().resolve(), *Path(__file__).resolve().parents]
    for candidate in candidates:
        if (candidate / "schemas" / "v0.1" / "entity-manifest.schema.json").is_file():
            return candidate
    raise ContractError("Cannot locate schemas/v0.1. Run the prototype from an LDU repository checkout.")


def load_entity_schema() -> dict[str, Any]:
    path = find_repo_root() / "schemas" / "v0.1" / "entity-manifest.schema.json"
    return json.loads(path.read_text(encoding="utf-8"))


def validate_entity(manifest: dict[str, Any]) -> None:
    try:
        validate(manifest, load_entity_schema(), format_checker=FormatChecker())
    except Exception as exc:
        raise ContractError(str(exc)) from exc
