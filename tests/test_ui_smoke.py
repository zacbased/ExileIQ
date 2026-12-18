import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtCore import QSettings
from PySide6.QtWidgets import QApplication

from exileiq.ui.main_window import MainWindow


def test_main_window_constructs_and_closes(monkeypatch, tmp_path):
    monkeypatch.setenv("LOCALAPPDATA", str(tmp_path))
    app = QApplication.instance() or QApplication([])
    app.setApplicationName("ExileIQTests")
    app.setOrganizationName("ZacBasedTests")
    QSettings().clear()

    window = MainWindow()
    assert window.windowTitle() == "ExileIQ"
    assert window.character_combo.count() == 1
    window.close()
