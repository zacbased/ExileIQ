"""ExileIQ application entry point and frozen PoB worker dispatch."""
from __future__ import annotations

import sys
from pathlib import Path


def _prepare_engine_imports() -> None:
    root = Path(__file__).resolve().parents[2]
    engine_src = root / "vendor" / "exilelens" / "src"
    if engine_src.is_dir() and str(engine_src) not in sys.path:
        sys.path.insert(0, str(engine_src))


def main() -> int:
    _prepare_engine_imports()

    # The persistent PoB2 subprocess re-enters the frozen executable with this
    # argument. Dispatch to ExileLens' worker before creating any Qt UI.
    if "--exilelens-worker" in sys.argv:
        from exilelens.worker import run_worker_entrypoint
        return run_worker_entrypoint()

    from PySide6.QtWidgets import QApplication
    from exileiq.ui.main_window import MainWindow

    app = QApplication(sys.argv)
    app.setApplicationName("ExileIQ")
    app.setOrganizationName("ZacBased")
    app.setStyle("Fusion")
    window = MainWindow()
    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
