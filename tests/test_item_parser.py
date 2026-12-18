from exileiq.comparison import ComparisonEngine
from exileiq.item_parser import parse_item_text
from exileiq.models import CharacterSummary, CharacterSnapshot


SAMPLE_ITEM = """Item Class: Body Armours
Rarity: Rare
Dread Shell
Full Plate
--------
Armour: 412
--------
Requirements:
Level: 58
--------
+78 to maximum Life
+34% to Fire Resistance
+22% to Cold Resistance
"""


def test_parse_copied_item_fields():
    item = parse_item_text(SAMPLE_ITEM)
    assert item.rarity == "Rare"
    assert item.display_name == "Dread Shell Full Plate"
    assert item.item_class == "Body Armours"
    assert item.raw_hash
    assert any("+78 to maximum Life" in line for line in item.stat_lines)


def test_reject_non_item_clipboard_text():
    try:
        parse_item_text("just some text")
    except ValueError as exc:
        assert "doesn't look like" in str(exc)
    else:
        raise AssertionError("Expected invalid clipboard text to be rejected")


def test_comparison_never_guesses_upgrade():
    character = CharacterSummary(id="x", name="Test", is_demo=False)
    snapshot = CharacterSnapshot.now(character, available_fields=("character.name",))
    result = ComparisonEngine().compare(parse_item_text(SAMPLE_ITEM), snapshot)
    assert result.verdict == "UNCERTAIN"
    assert "not safely calculate" in result.explanation
