"""Local snapshot storage with atomic writes."""
from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

from exileiq.models import CharacterSnapshot, CharacterSummary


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

    def load(self) -> CharacterSnapshot | None:
        payload = self.load_raw()
        if not payload:
            return None
        try:
            character = CharacterSummary(**payload["character"])
            return CharacterSnapshot(
                character=character,
                synced_at=payload["synced_at"],
                equipment=payload.get("equipment", {}),
                skills=payload.get("skills", []),
                passives=payload.get("passives", []),
                available_fields=tuple(payload.get("available_fields", ())),
                unavailable_fields=tuple(payload.get("unavailable_fields", ())),
                source=payload.get("source", "unknown"),
            )
        except (KeyError, TypeError, ValueError):
            return None

    def clear(self) -> None:
        self.path.unlink(missing_ok=True)
