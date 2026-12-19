import os
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtCore import QSettings
from PySide6.QtWidgets import QApplication

from exileiq.pob_runtime import ENGINE_ROOT, ENGINE_SOURCE, Pob2Runtime, find_pob2_installation
from exileiq.ui.main_window import MainWindow


def test_pinned_pob_engine_submodule_is_present():
    assert (ENGINE_ROOT / "LICENSE").is_file()
    assert (ENGINE_SOURCE / "exilelens" / "engine.py").is_file()
    assert (ENGINE_ROOT / "runtime" / "lua" / "bridge.lua").is_file()


def test_pob_installation_detection_is_safe_to_call():
    found = find_pob2_installation()
    assert found is None or Path(found).is_dir()


def test_main_window_constructs_and_closes(monkeypatch, tmp_path):
    monkeypatch.setenv("LOCALAPPDATA", str(tmp_path))
    app = QApplication.instance() or QApplication([])
    app.setApplicationName("ExileIQTests")
    app.setOrganizationName("ZacBasedTests")
    QSettings().clear()

    window = MainWindow()
    assert window.windowTitle() == "ExileIQ"
    assert window.load_engine_button.text() == "Load calculation engine"
    assert window.import_maxroll_button.text() == "Import Maxroll Build"
    assert window.maxroll_url_input.placeholderText().startswith("Paste Maxroll PoB2 link")
    assert window.refresh_build_button.text() == "Update Full Build"
    assert not window.refresh_build_button.isEnabled()
    assert not window.pob_ready
    window.close()
