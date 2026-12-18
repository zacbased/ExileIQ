from pathlib import Path

def test_project_metadata_exists():
    root = Path(__file__).resolve().parents[1]
    assert (root / "pyproject.toml").exists()
    assert (root / "docs" / "ARCHITECTURE.md").exists()
