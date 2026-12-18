"""Provider contract for character data sources."""
from __future__ import annotations

from typing import Protocol

from exileiq.models import CharacterSummary, CharacterSnapshot


class CharacterProvider(Protocol):
    provider_name: str

    def list_characters(self) -> list[CharacterSummary]: ...
    def sync_character(self, character_id: str) -> CharacterSnapshot: ...
