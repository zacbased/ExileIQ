"""Comparison boundary.

Until a validated PoB2-compatible calculation worker is integrated, this
service always returns UNCERTAIN. It must never substitute a generic score.
"""
from exileiq.models import CharacterSnapshot, ComparisonResult, ParsedItem


class ComparisonEngine:
    def compare(self, item: ParsedItem, snapshot: CharacterSnapshot | None) -> ComparisonResult:
        if snapshot is None:
            return ComparisonResult(
                verdict="UNCERTAIN",
                headline="Character data unavailable",
                explanation="Sync a character before comparing items.",
                warnings=("No character snapshot is loaded.",),
            )
        if snapshot.character.is_demo:
            return ComparisonResult(
                verdict="UNCERTAIN",
                headline="Demo item captured",
                explanation="This is sample data. Demo profiles cannot produce real upgrade verdicts.",
                warnings=("Demo character data is not connected to your game account.",
                          "The validated PoE2 calculation engine is not integrated yet."),
            )
        return ComparisonResult(
            verdict="UNCERTAIN",
            headline="Calculation engine not ready",
            explanation="The item was captured, but ExileIQ cannot safely calculate an upgrade yet.",
            warnings=("No measured PoB2 calculation was performed.",),
        )
