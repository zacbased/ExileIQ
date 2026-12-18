from pathlib import Path

from exileiq.providers.demo import DemoCharacterProvider
from exileiq.snapshot_store import SnapshotStore


def test_demo_provider_returns_explicit_demo_profiles():
    provider = DemoCharacterProvider()
    characters = provider.list_characters()
    assert characters
    assert all(character.is_demo for character in characters)
    snapshot = provider.sync_character(characters[0].id)
    assert snapshot.character.is_demo
    assert "equipment" in snapshot.unavailable_fields


def test_snapshot_store_round_trip(tmp_path: Path):
    provider = DemoCharacterProvider()
    character = provider.list_characters()[0]
    snapshot = provider.sync_character(character.id)
    store = SnapshotStore(tmp_path)
    store.save(snapshot)
    payload = store.load_raw()
    assert payload is not None
    assert payload["character"]["name"] == character.name
    assert payload["source"] == "demo"
    restored = store.load()
    assert restored is not None
    assert restored.character.name == character.name
    assert restored.character.is_demo is True
