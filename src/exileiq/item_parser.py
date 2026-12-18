"""Conservative parser for the text copied from a hovered PoE2 item.

Parsing is deliberately separate from stat evaluation. A successfully parsed
item is not, by itself, evidence that the item is an upgrade.
"""
from __future__ import annotations

import hashlib
import re

from exileiq.models import ParsedItem


_SECTION_MARKERS = {
    "--------",
    "Implicits:",
    "Explicits:",
    "Requirements:",
    "Sockets:",
    "Rune Sockets:",
    "Quality:",
}


def parse_item_text(text: str) -> ParsedItem:
    if not text or not text.strip():
        raise ValueError("The clipboard did not contain item text.")

    lines = [line.strip() for line in text.replace("\r", "").split("\n") if line.strip()]
    if len(lines) < 2 or not any(line.startswith("Rarity:") for line in lines[:3]):
        raise ValueError("This doesn't look like a copied Path of Exile item.")

    rarity_index = next(i for i, line in enumerate(lines) if line.startswith("Rarity:"))
    rarity = lines[rarity_index].partition(":")[2].strip() or None
    name_lines: list[str] = []
    for line in lines[rarity_index + 1:]:
        if line in _SECTION_MARKERS or line.startswith(("Item Level:", "Requirements:", "Sockets:")):
            break
        if line.startswith(("Unidentified", "Corrupted", "Mirrored", "Split")):
            continue
        name_lines.append(line)
        if len(name_lines) == 2:
            break

    if not name_lines:
        raise ValueError("The item name could not be identified.")

    display_name = " ".join(name_lines)
    item_class = None
    for line in lines:
        if line.startswith("Item Class:"):
            item_class = line.partition(":")[2].strip() or None
            break

    base_type = name_lines[-1] if len(name_lines) > 1 else name_lines[0]
    level_match = re.search(r"Requires Level\s+(\d+)", text)
    stat_lines = tuple(
        line for line in lines
        if line not in _SECTION_MARKERS
        and not line.startswith(("Rarity:", "Item Class:", "Item Level:", "Requires Level"))
        and line not in name_lines
    )
    digest = hashlib.sha256(text.encode("utf-8", errors="replace")).hexdigest()
    return ParsedItem(
        raw_name="\n".join(name_lines),
        display_name=display_name,
        rarity=rarity,
        item_class=item_class,
        base_type=base_type,
        level_requirement=int(level_match.group(1)) if level_match else None,
        stat_lines=stat_lines,
        raw_hash=digest,
    )
