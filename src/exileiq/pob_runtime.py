"""Adapter to the pinned, MIT-licensed PoB2 evaluation engine.

The engine is vendored as a Git submodule so ExileIQ uses PoB's real parser and
calculation routines instead of reimplementing game mechanics or stat weights.
"""
from __future__ import annotations

import sys
from pathlib import Path
from typing import Any

IS_FROZEN = bool(getattr(sys, "frozen", False))
REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
ENGINE_ROOT = Path(getattr(sys, "_MEIPASS", REPOSITORY_ROOT)) if IS_FROZEN else REPOSITORY_ROOT / "vendor" / "exilelens"
ENGINE_SOURCE = ENGINE_ROOT / "src"

if not IS_FROZEN and not (ENGINE_SOURCE / "exilelens" / "engine.py").is_file():
    raise RuntimeError(
        "The PoB2 evaluation engine is missing. Clone ExileIQ with "
        "'git clone --recurse-submodules' so vendor/exilelens is downloaded."
    )

if not IS_FROZEN and str(ENGINE_SOURCE) not in sys.path:
    sys.path.insert(0, str(ENGINE_SOURCE))

from exilelens.config import PobConfig, detect_common_pob_installation, validate_pob_path  # noqa: E402
from exilelens.engine import Engine  # noqa: E402
from exilelens.items.cache import ItemPipelineCache  # noqa: E402
from exilelens.items.evaluation import evaluate_item  # noqa: E402
from exilelens.items.raw_input import ItemInputSource  # noqa: E402


def find_pob2_installation() -> Path | None:
    """Find a supported local PoB2 installation using the engine's bounded checks."""
    return detect_common_pob_installation()


class Pob2Runtime:
    """One warm PoB2 subprocess and one selected local build baseline."""

    def __init__(self, pob_path: str | Path, build_path: str | Path) -> None:
        self.pob_path = Path(pob_path).expanduser().resolve()
        self.build_path = Path(build_path).expanduser().resolve()
        self.engine: Engine | None = None
        self.cache = ItemPipelineCache()
        self.build_info: dict[str, Any] | None = None

    def start(self) -> dict[str, Any]:
        validate_pob_path(PobConfig(self.pob_path))
        self.engine = Engine(PobConfig(self.pob_path), use_subprocess=True)
        self.engine.start()
        self.engine.load_build(self.build_path, context="MAP")
        self.build_info = self.engine.get_build_info()
        return self.build_info

    def refresh_build(self) -> dict[str, Any]:
        """Reboot PoB2 and re-parse the selected saved build, even if its file is unchanged.

        This is the explicit user-requested full refresh. Recreating the worker ensures
        PoB2 recalculates the baseline instead of merely trusting the cached revision.
        """
        if self.engine is None:
            raise RuntimeError("The PoB2 engine has not been started.")
        self.engine.shutdown()
        self.engine = None
        self.cache = ItemPipelineCache()
        engine = Engine(PobConfig(self.pob_path), use_subprocess=True)
        try:
            engine.start()
            engine.load_build(self.build_path, context="MAP")
            info = engine.get_build_info()
        except Exception:
            engine.shutdown()
            raise
        self.engine = engine
        self.build_info = info
        return info

    def evaluate(self, item_text: str) -> dict[str, Any]:
        if self.engine is None:
            raise RuntimeError("The PoB2 engine has not been started.")
        if not item_text.strip():
            raise ValueError("No item text was copied from Path of Exile 2.")
        # ensure_build_ready checks the linked XML revision. If the user updates
        # their PoB2 build, it reloads once; ordinary item checks do not require
        # any per-item export or manual build reload.
        return evaluate_item(
            item_text,
            self.engine,
            build_path=str(self.build_path),
            context="MAP",
            source=ItemInputSource.CLIPBOARD,
            cache=self.cache,
        )

    def shutdown(self) -> None:
        if self.engine is not None:
            self.engine.shutdown()
            self.engine = None
