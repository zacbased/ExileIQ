"""ExileIQ application entry point and frozen PoB worker dispatch."""
from __future__ import annotations

import sys
import tempfile
import traceback
from pathlib import Path


def _prepare_engine_imports() -> None:
    root = Path(__file__).resolve().parents[2]
    engine_src = root / "vendor" / "exilelens" / "src"
    if engine_src.is_dir() and str(engine_src) not in sys.path:
        sys.path.insert(0, str(engine_src))


def main() -> int:
    _prepare_engine_imports()

    if "--exileiq-package-smoke" in sys.argv:
        # CI runs this against the frozen folder to prove worker modules and
        # bundled Lua assets are present before publishing the artifact. A
        # windowed PyInstaller executable has no console, so persist failures
        # to a temp log that the workflow can print.
        try:
            from exilelens.engine import Engine  # noqa: F401
            from exilelens.worker import run_worker_entrypoint  # noqa: F401
            from exileiq.pob_runtime import Pob2Runtime  # noqa: F401

            bundle_root = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parents[2]))
            bridge = bundle_root / "runtime" / "lua" / "bridge.lua"
            if not bridge.is_file():
                raise RuntimeError(f"Packaged PoB2 Lua bridge is missing: {bridge}")
            return 0
        except BaseException:
            log_path = Path(tempfile.gettempdir()) / "ExileIQ-package-smoke.log"
            log_path.write_text(traceback.format_exc(), encoding="utf-8")
            return 1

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
