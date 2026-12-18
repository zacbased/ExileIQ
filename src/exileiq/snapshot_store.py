"""Local snapshot storage with atomic writes."""
from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

from exileiq.models import CharacterSnapshot


def default_data_dir() -> Path:
    root = os.environ.get("LOCALAPPDATA")
    if root:
        return Path(root) / "ZacBased" / "ExileIQ"
    return Path.home() / ".exileiq"


class SnapshotStore:
    def __init__(self, directory: Path | None = None) -> None:
        self.directory = directory or default_data_dir()
        self.directory.mkdir(parents=True, exist_ok=True)
        self.path = self.directory / "character_snapshot.json"

    def save(self, snapshot: CharacterSnapshot) -> None:
        payload = snapshot.to_dict()
        temporary = self.path.with_suffix(".tmp")
        temporary.write_text(json.dumps(payload, indent=2), encoding="utf-8")
        temporary.replace(self.path)

    def load_raw(self) -> dict[str, Any] | None:
        if not self.path.exists():
            return None
        try:
            return json.loads(self.path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            return None

    def clear(self) -> None:
        self.path.unlink(missing_ok=True)
