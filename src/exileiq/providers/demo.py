"""Clearly labeled local demo provider; it never contacts GGG."""
from __future__ import annotations

from exileiq.models import CharacterSummary, CharacterSnapshot


class DemoCharacterProvider:
    provider_name = "demo"

    def __init__(self) -> None:
        self._characters = [
            CharacterSummary(
                id="demo-duelist-01",
                name="DemoDuelist",
                class_name="Duelist",
                level=72,
                league="Demo League",
                source="demo",
                is_demo=True,
            ),
            CharacterSummary(
                id="demo-sorceress-01",
                name="DemoSorceress",
                class_name="Sorceress",
                level=45,
                league="Demo League",
                source="demo",
                is_demo=True,
            ),
        ]

    def list_characters(self) -> list[CharacterSummary]:
        return list(self._characters)

    def sync_character(self, character_id: str) -> CharacterSnapshot:
        character = next((c for c in self._characters if c.id == character_id), None)
        if character is None:
            raise ValueError("That demo character does not exist.")
        return CharacterSnapshot.now(
            character,
            equipment={},
            skills=[],
            passives=[],
            available_fields=("character.name", "character.class", "character.level", "character.league"),
            unavailable_fields=("equipment", "skills", "passives", "calculated_stats"),
            source="demo",
        )
