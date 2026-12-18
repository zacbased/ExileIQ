"""Small, explicit domain models used by ExileIQ.

These models intentionally preserve unknown fields. Missing API data must never
be silently converted into a zero or a guessed value.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass(frozen=True)
class CharacterSummary:
    id: str
    name: str
    class_name: str = "Unknown"
    level: int | None = None
    league: str | None = None
    source: str = "demo"
    is_demo: bool = False


@dataclass(frozen=True)
class CharacterSnapshot:
    character: CharacterSummary
    synced_at: str
    equipment: dict[str, Any] = field(default_factory=dict)
    skills: list[dict[str, Any]] = field(default_factory=list)
    passives: list[str] = field(default_factory=list)
    available_fields: tuple[str, ...] = ()
    unavailable_fields: tuple[str, ...] = ()
    source: str = "demo"

    @classmethod
    def now(cls, character: CharacterSummary, **kwargs: Any) -> "CharacterSnapshot":
        return cls(character=character, synced_at=datetime.now(timezone.utc).isoformat(), **kwargs)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class ParsedItem:
    raw_name: str
    display_name: str
    rarity: str | None
    item_class: str | None
    base_type: str | None
    level_requirement: int | None
    stat_lines: tuple[str, ...]
    raw_hash: str


@dataclass(frozen=True)
class ComparisonResult:
    verdict: str
    headline: str
    explanation: str
    deltas: tuple[str, ...] = ()
    confidence: str = "none"
    warnings: tuple[str, ...] = ()
