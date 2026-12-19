"""ExileIQ desktop application: one-time PoB2 baseline setup + in-game item checks."""
from __future__ import annotations

from datetime import datetime
from pathlib import Path

from PySide6.QtCore import QSettings, QThread, Qt, Signal
from PySide6.QtWidgets import (
    QCheckBox, QFileDialog, QFrame, QHBoxLayout, QLabel, QLineEdit, QMainWindow,
    QMessageBox, QPushButton, QStackedWidget, QVBoxLayout, QWidget,
)

from exileiq.hotkey import HotkeyService
from exileiq.maxroll_import import import_maxroll_build
from exileiq.overlay import ItemOverlay
from exileiq.pob_worker import PobWorker


DARK_STYLESHEET = """
QMainWindow, QWidget#root { background: #10151d; color: #e8edf5; }
QWidget { color: #e8edf5; font-family: 'Segoe UI'; font-size: 10pt; }
QFrame#sidebar { background: #0b1017; border-right: 1px solid #202b3a; }
QFrame#card { background: #171f2b; border: 1px solid #263448; border-radius: 12px; }
QFrame#hero { background: #142338; border: 1px solid #25466c; border-radius: 14px; }
QLabel#muted { color: #9aa9bc; }
QLabel#eyebrow { color: #68aafc; font-size: 9pt; font-weight: 700; letter-spacing: 1px; }
QLabel#heading { font-size: 23pt; font-weight: 700; }
QLabel#cardTitle { font-size: 12pt; font-weight: 700; }
QPushButton { background: #202c3b; border: 1px solid #33465e; border-radius: 8px; padding: 9px 14px; }
QPushButton:hover { background: #293b51; border-color: #4d78a8; }
QPushButton#primary { background: #2878d0; border: 1px solid #398be5; color: white; font-weight: 700; }
QPushButton#primary:hover { background: #3489e8; }
QPushButton#nav { text-align: left; padding: 11px 14px; border: 0; background: transparent; color: #b8c5d6; }
QPushButton#nav:checked { background: #1a2b40; color: #80baff; border-left: 3px solid #3994f5; }
QCheckBox { spacing: 10px; padding: 7px 2px; }
QCheckBox::indicator { width: 17px; height: 17px; }
QLabel#warning { color: #f3c879; }
"""


class MaxrollImportThread(QThread):
    imported = Signal(str)
    failed = Signal(str)

    def __init__(self, url: str, destination: Path) -> None:
        super().__init__()
        self.url = url
        self.destination = destination

    def run(self) -> None:
        try:
            path = import_maxroll_build(self.url, self.destination)
        except Exception as exc:
            self.failed.emit(str(exc))
        else:
            self.imported.emit(str(path))


class MainWindow(QMainWindow):
    initialize_requested = Signal(str, str)
    evaluate_requested = Signal(str)
    refresh_requested = Signal()
    shutdown_requested = Signal()

    def __init__(self) -> None:
        super().__init__()
        self.settings = QSettings()
        self.overlay = ItemOverlay()
        self.hotkey = HotkeyService()
        self.hotkey.item_captured.connect(self._on_item_captured)
        self.hotkey.status_changed.connect(self._set_hotkey_status)
        self.pob_thread: QThread | None = None
        self.pob_worker: PobWorker | None = None
        self.pob_ready = False
        self.pob_path = ""
        self.build_path = ""

        self.setWindowTitle("ExileIQ")
        self.setMinimumSize(900, 620)
        self.resize(1080, 720)
        self.setStyleSheet(DARK_STYLESHEET)
        self._build_ui()
        self._load_settings()
        self._auto_detect_pob2()
        self._restore_engine_selection()

    def _card(self, title: str, description: str = "") -> tuple[QFrame, QVBoxLayout]:
        frame = QFrame()
        frame.setObjectName("card")
        box = QVBoxLayout(frame)
        box.setContentsMargins(18, 16, 18, 16)
        heading = QLabel(title)
        heading.setObjectName("cardTitle")
        box.addWidget(heading)
        if description:
            sub = QLabel(description)
            sub.setObjectName("muted")
            sub.setWordWrap(True)
            box.addWidget(sub)
        return frame, box

    def _build_ui(self) -> None:
        root = QWidget()
        root.setObjectName("root")
        layout = QHBoxLayout(root)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        sidebar = QFrame()
        sidebar.setObjectName("sidebar")
        sidebar.setFixedWidth(205)
        side = QVBoxLayout(sidebar)
        side.setContentsMargins(16, 24, 16, 20)
        brand = QLabel("EXILEIQ")
        brand.setStyleSheet("font-size: 20pt; font-weight: 800; letter-spacing: 2px; color: #75b7ff;")
        side.addWidget(brand)
        tagline = QLabel("POE2 ITEM INTELLIGENCE")
        tagline.setObjectName("eyebrow")
        side.addWidget(tagline)
        side.addSpacing(32)

        self.stack = QStackedWidget()
        pages = [("Overview", self._overview_page()), ("Settings", self._settings_page())]
        self.nav_buttons = []
        for index, (name, page) in enumerate(pages):
            button = QPushButton(name)
            button.setObjectName("nav")
            button.setCheckable(True)
            button.clicked.connect(lambda checked=False, i=index: self._navigate(i))
            side.addWidget(button)
            self.nav_buttons.append(button)
            self.stack.addWidget(page)
        side.addStretch(1)
        foot = QLabel("INDEPENDENT FAN PROJECT\nThis product isn't affiliated with or endorsed by Grinding Gear Games in any way.")
        foot.setObjectName("muted")
        foot.setWordWrap(True)
        side.addWidget(foot)

        content = QWidget()
        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(28, 24, 28, 24)
        content_layout.addWidget(self.stack)
        layout.addWidget(sidebar)
        layout.addWidget(content, 1)
        self.setCentralWidget(root)
        self._navigate(0)

    def _overview_page(self) -> QWidget:
        page = QWidget()
        layout = QVBoxLayout(page)
        eyebrow = QLabel("YOUR POE2 COMPANION")
        eyebrow.setObjectName("eyebrow")
        layout.addWidget(eyebrow)
        title = QLabel("Know before you equip.")
        title.setObjectName("heading")
        layout.addWidget(title)
        intro = QLabel(
            "ExileIQ runs Path of Building 2's real calculation engine locally. "
            "Set your baseline once, then check items in-game with a hotkey."
        )
        intro.setObjectName("muted")
        intro.setWordWrap(True)
        layout.addWidget(intro)
        layout.addSpacing(12)

        setup, setup_box = self._card(
            "1. Connect your local build",
            "Select your Path of Building 2 installation and one saved PoB2 build. "
            "You do not need to export or import again for every item.",
        )
        self.pob_path_label = QLabel("PoB2 installation: searching…")
        self.pob_path_label.setObjectName("muted")
        self.pob_path_label.setWordWrap(True)
        setup_box.addWidget(self.pob_path_label)
        choose_pob = QPushButton("Choose PoB2 folder")
        choose_pob.clicked.connect(self._choose_pob_folder)
        setup_box.addWidget(choose_pob, 0, Qt.AlignmentFlag.AlignLeft)
        self.build_path_label = QLabel("Build: no saved PoB2 build selected")
        self.build_path_label.setObjectName("muted")
        self.build_path_label.setWordWrap(True)
        setup_box.addWidget(self.build_path_label)
        self.maxroll_url_input = QLineEdit()
        self.maxroll_url_input.setPlaceholderText("Paste Maxroll PoB2 link (maxroll.gg/poe2/pob/...)")
        self.maxroll_url_input.setClearButtonEnabled(True)
        setup_box.addWidget(self.maxroll_url_input)
        self.import_maxroll_button = QPushButton("Import Maxroll Build")
        self.import_maxroll_button.setObjectName("primary")
        self.import_maxroll_button.clicked.connect(self._import_maxroll_build)
        setup_box.addWidget(self.import_maxroll_button, 0, Qt.AlignmentFlag.AlignLeft)
        self.maxroll_import_thread: MaxrollImportThread | None = None
        choose_build = QPushButton("Choose saved PoB2 build (.xml) — advanced")
        choose_build.clicked.connect(self._choose_build_file)
        setup_box.addWidget(choose_build, 0, Qt.AlignmentFlag.AlignLeft)
        self.load_engine_button = QPushButton("Load calculation engine")
        self.load_engine_button.setObjectName("primary")
        self.load_engine_button.clicked.connect(self._start_pob_engine)
        setup_box.addWidget(self.load_engine_button, 0, Qt.AlignmentFlag.AlignLeft)
        self.refresh_build_button = QPushButton("Update Full Build")
        self.refresh_build_button.setObjectName("primary")
        self.refresh_build_button.setEnabled(False)
        self.refresh_build_button.setToolTip(
            "Restart the local PoB2 calculation worker and fully reload your selected saved build."
        )
        self.refresh_build_button.clicked.connect(self._refresh_full_build)
        setup_box.addWidget(self.refresh_build_button, 0, Qt.AlignmentFlag.AlignLeft)
        self.build_freshness_label = QLabel("Build has not been refreshed this session.")
        self.build_freshness_label.setObjectName("muted")
        self.build_freshness_label.setWordWrap(True)
        setup_box.addWidget(self.build_freshness_label)
        self.pob_status = QLabel("Waiting for setup.")
        self.pob_status.setObjectName("muted")
        self.pob_status.setWordWrap(True)
        setup_box.addWidget(self.pob_status)
        layout.addWidget(setup)

        workflow, workflow_box = self._card(
            "2. Check items while playing",
            "Once the build is loaded, launch Path of Exile 2, hover an item, and press Ctrl+Shift+I.",
        )
        self.readiness_label = QLabel("NOT READY")
        self.readiness_label.setStyleSheet("font-size: 15pt; font-weight: 700; color: #f0c36d;")
        workflow_box.addWidget(self.readiness_label)
        self.hotkey_status = QLabel("Enable the global hotkey in Settings after loading your build.")
        self.hotkey_status.setObjectName("muted")
        self.hotkey_status.setWordWrap(True)
        workflow_box.addWidget(self.hotkey_status)
        self.character_summary = QLabel("No PoB2 character loaded.")
        self.character_summary.setObjectName("muted")
        self.character_summary.setWordWrap(True)
        workflow_box.addWidget(self.character_summary)
        layout.addWidget(workflow)

        note, note_box = self._card(
            "How ExileIQ stays accurate",
            "PoB2 measures the candidate against your equipped item. Missing mechanics, unsupported items, "
            "or incomplete evidence are reported as UNCERTAIN or UNSUPPORTED — never guessed.",
        )
        note_label = QLabel(
            "Your selected PoB2 XML is the baseline. If you change your gear, skills, or passives, save the "
            "updated build in PoB2; ExileIQ detects the file revision and refreshes its calculation state."
        )
        note_label.setObjectName("muted")
        note_label.setWordWrap(True)
        note_box.addWidget(note_label)
        layout.addWidget(note)
        layout.addStretch(1)
        return page

    def _settings_page(self) -> QWidget:
        page = QWidget()
        layout = QVBoxLayout(page)
        title = QLabel("Settings")
        title.setObjectName("heading")
        layout.addWidget(title)
        desc = QLabel("Keep the in-game workflow simple. Enable only the features you want.")
        desc.setObjectName("muted")
        layout.addWidget(desc)

        overlay_card, overlay = self._card(
            "In-game item check",
            "The hotkey only acts when Path of Exile is the foreground window. "
            "Clipboard text is read once after a manual hotkey press.",
        )
        self.hotkey_toggle = QCheckBox("Enable global item-check hotkey (Ctrl+Shift+I)")
        self.hotkey_toggle.setChecked(False)
        self.compact_overlay = QCheckBox("Use compact result overlay")
        self.compact_overlay.setChecked(True)
        overlay.addWidget(self.hotkey_toggle)
        overlay.addWidget(self.compact_overlay)
        self.hotkey_toggle.toggled.connect(self._toggle_hotkey)
        self.compact_overlay.toggled.connect(self._save_settings)
        layout.addWidget(overlay_card)

        data_card, data = self._card(
            "Local data and privacy",
            "Character build files and calculations stay on this PC. ExileIQ does not ask for your GGG password, "
            "session cookie, or POESESSID.",
        )
        self.history_toggle = QCheckBox("Save local item-check history (not implemented yet)")
        self.history_toggle.setChecked(False)
        self.history_toggle.setEnabled(False)
        data.addWidget(self.history_toggle)
        layout.addWidget(data_card)
        layout.addStretch(1)
        return page

    def _auto_detect_pob2(self) -> None:
        try:
            from exileiq.pob_runtime import find_pob2_installation
            found = find_pob2_installation()
            if found and not self.pob_path:
                self.pob_path = str(found)
        except Exception as exc:
            self.pob_status.setText(f"PoB2 engine component unavailable: {exc}")
        self._refresh_path_labels()

    def _restore_engine_selection(self) -> None:
        if self.pob_path and self.build_path and Path(self.pob_path).is_dir() and Path(self.build_path).is_file():
            self._start_pob_engine()

    def _refresh_path_labels(self) -> None:
        self.pob_path_label.setText(
            f"PoB2 installation: {self.pob_path}" if self.pob_path else "PoB2 installation: not found — choose its folder."
        )
        self.build_path_label.setText(
            f"Build: {self.build_path}" if self.build_path else "Build: no saved PoB2 build selected."
        )

    def _choose_pob_folder(self) -> None:
        selected = QFileDialog.getExistingDirectory(self, "Select Path of Building 2 folder", self.pob_path)
        if selected:
            self.pob_path = selected
            self.settings.setValue("engine/pob_path", selected)
            self._refresh_path_labels()

    def _import_maxroll_build(self) -> None:
        url = self.maxroll_url_input.text().strip()
        if not url:
            self.pob_status.setText("Paste your Maxroll PoB2 share link first.")
            self.maxroll_url_input.setFocus()
            return
        if self.maxroll_import_thread is not None and self.maxroll_import_thread.isRunning():
            return
        destination = Path.home() / "AppData" / "Local" / "ExileIQ" / "ImportedBuilds"
        self.import_maxroll_button.setEnabled(False)
        self.import_maxroll_button.setText("Downloading build…")
        self.pob_status.setText("Downloading and validating your Maxroll build…")
        self.maxroll_import_thread = MaxrollImportThread(url, destination)
        self.maxroll_import_thread.imported.connect(self._on_maxroll_imported)
        self.maxroll_import_thread.failed.connect(self._on_maxroll_import_failed)
        self.maxroll_import_thread.finished.connect(self._on_maxroll_import_finished)
        self.maxroll_import_thread.start()

    def _on_maxroll_imported(self, path: str) -> None:
        self.build_path = path
        self.settings.setValue("engine/build_path", path)
        self._refresh_path_labels()
        self.pob_status.setText("Maxroll build imported and validated. Loading the calculation engine…")
        if self.pob_path and Path(self.pob_path).is_dir():
            self._start_pob_engine()
        else:
            self.pob_status.setText("Build imported. Select your Path of Building 2 installation folder, then load the engine.")

    def _on_maxroll_import_failed(self, message: str) -> None:
        self.pob_status.setText(f"Maxroll import failed: {message}")
        QMessageBox.warning(self, "Couldn't import Maxroll build", message)

    def _on_maxroll_import_finished(self) -> None:
        self.import_maxroll_button.setEnabled(True)
        self.import_maxroll_button.setText("Import Maxroll Build")

    def _choose_build_file(self) -> None:
        start = str(Path.home() / "Documents" / "Path of Building (PoE2)" / "Builds")
        if self.build_path:
            start = str(Path(self.build_path).parent)
        selected, _ = QFileDialog.getOpenFileName(
            self, "Select saved Path of Building 2 build", start, "PoB2 build files (*.xml)"
        )
        if selected:
            self.build_path = selected
            self.settings.setValue("engine/build_path", selected)
            self._refresh_path_labels()

    def _start_pob_engine(self) -> None:
        if not self.pob_path or not Path(self.pob_path).is_dir():
            QMessageBox.information(self, "Select Path of Building 2", "Choose the folder where PoB2 is installed.")
            return
        if not self.build_path or not Path(self.build_path).is_file():
            QMessageBox.information(self, "Select a PoB2 build", "Choose a saved build (.xml) from Path of Building 2.")
            return
        if self.pob_thread is not None and self.pob_thread.isRunning():
            self.pob_status.setText("The PoB2 worker is already running.")
            return

        self.settings.setValue("engine/pob_path", self.pob_path)
        self.settings.setValue("engine/build_path", self.build_path)
        self.pob_ready = False
        self.readiness_label.setText("STARTING ENGINE…")
        self.pob_status.setText("Starting a persistent local Path of Building 2 worker. First launch may take a little while.")
        self.load_engine_button.setEnabled(False)

        self.pob_thread = QThread(self)
        self.pob_worker = PobWorker()
        self.pob_worker.moveToThread(self.pob_thread)
        self.initialize_requested.connect(self.pob_worker.initialize)
        self.evaluate_requested.connect(self.pob_worker.evaluate)
        self.refresh_requested.connect(self.pob_worker.refresh_build)
        self.shutdown_requested.connect(self.pob_worker.shutdown)
        self.pob_worker.ready.connect(self._on_pob_ready)
        self.pob_worker.failed.connect(self._on_pob_failed)
        self.pob_worker.evaluation_finished.connect(self._on_evaluation_finished)
        self.pob_worker.evaluation_failed.connect(self._on_evaluation_failed)
        self.pob_worker.build_refresh_finished.connect(self._on_build_refreshed)
        self.pob_worker.build_refresh_failed.connect(self._on_build_refresh_failed)
        self.pob_worker.finished.connect(self.pob_thread.quit)
        self.pob_thread.finished.connect(self._on_pob_thread_finished)
        self.pob_thread.start()
        self.initialize_requested.emit(self.pob_path, self.build_path)

    def _on_pob_ready(self, info: dict) -> None:
        self.pob_ready = True
        self.load_engine_button.setEnabled(True)
        name = info.get("build_name") or info.get("name") or Path(self.build_path).stem
        class_name = info.get("class_name") or info.get("class") or "Character"
        level = info.get("level")
        main_skill = info.get("main_skill") or info.get("main_skill_name") or "Main skill not identified"
        level_text = f" · Level {level}" if level is not None else ""
        self.character_summary.setText(f"{name} · {class_name}{level_text}\nMain skill: {main_skill}")
        self.pob_status.setText("PoB2 engine loaded. Your selected build is ready for in-game item checks.")
        self.refresh_build_button.setEnabled(True)
        self.build_freshness_label.setText("Build loaded. Use Update Full Build whenever you want a fresh calculation baseline.")
        self.readiness_label.setText("READY")
        self.readiness_label.setStyleSheet("font-size: 15pt; font-weight: 700; color: #74d99f;")
        if self.hotkey_toggle.isChecked():
            self.hotkey_status.setText("Ready. Hover an item in PoE2 and press Ctrl+Shift+I.")

    def _on_pob_failed(self, message: str) -> None:
        self.pob_ready = False
        self.load_engine_button.setEnabled(True)
        self.refresh_build_button.setEnabled(False)
        self.readiness_label.setText("ENGINE ERROR")
        self.readiness_label.setStyleSheet("font-size: 15pt; font-weight: 700; color: #f0c36d;")
        self.pob_status.setText(message)
        QMessageBox.warning(self, "Couldn't load the PoB2 build", message)

    def _refresh_full_build(self) -> None:
        if self.pob_thread is None or not self.pob_thread.isRunning():
            self.pob_status.setText("Load your PoB2 build before refreshing it.")
            return
        self.refresh_build_button.setEnabled(False)
        self.load_engine_button.setEnabled(False)
        self.pob_status.setText("Updating your full build… restarting PoB2 calculations and reloading the saved character.")
        self.build_freshness_label.setText("Refresh in progress. Item checks will be available again when complete.")
        self.readiness_label.setText("UPDATING BUILD…")
        self.readiness_label.setStyleSheet("font-size: 15pt; font-weight: 700; color: #f0c36d;")
        self.refresh_requested.emit()

    def _on_build_refreshed(self, info: dict) -> None:
        self.pob_ready = True
        self.refresh_build_button.setEnabled(True)
        self.load_engine_button.setEnabled(True)
        name = info.get("build_name") or info.get("name") or Path(self.build_path).stem
        class_name = info.get("class_name") or info.get("class") or "Character"
        level = info.get("level")
        main_skill = info.get("main_skill") or info.get("main_skill_name") or "Main skill not identified"
        level_text = f" · Level {level}" if level is not None else ""
        self.character_summary.setText(f"{name} · {class_name}{level_text}\nMain skill: {main_skill}")
        refreshed = datetime.now().astimezone().strftime("%b %d, %Y at %I:%M:%S %p %Z")
        self.build_freshness_label.setText(f"Last full refresh: {refreshed}. Saved PoB2 build reloaded and calculations reinitialized.")
        self.pob_status.setText("Full build refresh complete. ExileIQ is ready for item checks.")
        self.readiness_label.setText("READY")
        self.readiness_label.setStyleSheet("font-size: 15pt; font-weight: 700; color: #74d99f;")
        if self.hotkey_toggle.isChecked():
            self.hotkey_status.setText("Build refreshed. Hover an item in PoE2 and press Ctrl+Shift+I.")

    def _on_build_refresh_failed(self, message: str) -> None:
        self.pob_ready = False
        self.refresh_build_button.setEnabled(self.pob_thread is not None and self.pob_thread.isRunning())
        self.load_engine_button.setEnabled(True)
        self.readiness_label.setText("REFRESH FAILED")
        self.readiness_label.setStyleSheet("font-size: 15pt; font-weight: 700; color: #f0c36d;")
        self.pob_status.setText(message)
        self.build_freshness_label.setText("Refresh failed. Do not rely on item comparisons until the build is loaded successfully.")
        QMessageBox.warning(self, "Couldn't refresh the full build", message)

    def _on_pob_thread_finished(self) -> None:
        self.initialize_requested.disconnect()
        self.evaluate_requested.disconnect()
        self.refresh_requested.disconnect()
        self.shutdown_requested.disconnect()
        self.pob_thread = None
        self.pob_worker = None
        self.pob_ready = False
        self.refresh_build_button.setEnabled(False)

    def _on_item_captured(self, text: str) -> None:
        if not text.strip():
            self._set_hotkey_status("No item text was copied. Hover an item and try again.")
            return
        if not self.pob_ready:
            self._set_hotkey_status("Load a saved PoB2 build in ExileIQ before checking items.")
            return
        self.hotkey_status.setText("Checking item with Path of Building 2…")
        self.overlay.show_checking("Checking copied item…")
        self.evaluate_requested.emit(text)

    def _on_evaluation_finished(self, payload: dict) -> None:
        recommendation = payload.get("recommendation") or {}
        outcome = recommendation.get("evaluation_outcome") or {}
        verdict = str(outcome.get("verdict") or recommendation.get("verdict") or "UNCERTAIN")
        reason = str(outcome.get("verdict_reason") or recommendation.get("verdict_explanation") or
                     "PoB2 completed the comparison, but no concise explanation was supplied.")
        metadata = payload.get("metadata") or {}
        pob_parse = payload.get("pob_parse") or {}
        item_name = str(metadata.get("name") or pob_parse.get("display_name") or "Captured item")
        profile = recommendation.get("metric_profile") or recommendation.get("normalized_metrics") or {}
        rows = []
        labels = [
            ("primary_offense", "Damage"), ("ehp", "Effective HP"), ("life", "Life"),
            ("energy_shield", "Energy Shield"), ("fire_res", "Fire res"),
            ("cold_res", "Cold res"), ("lightning_res", "Lightning res"),
            ("chaos_res", "Chaos res"), ("movement_speed", "Move speed"),
        ]
        for key, label in labels:
            entry = profile.get(key)
            if not isinstance(entry, dict):
                continue
            before, after = entry.get("current"), entry.get("candidate")
            delta = entry.get("absolute_delta")
            pct = entry.get("percent_delta")
            if before is None or after is None:
                continue
            try:
                line = f"{label}: {before:,.1f} → {after:,.1f}"
                if pct is not None:
                    line += f" ({pct:+.1f}%)"
                elif delta is not None:
                    line += f" ({delta:+.1f})"
                rows.append(line)
            except (TypeError, ValueError):
                continue
            if len(rows) == 5:
                break
        warnings = []
        quality = outcome.get("quality")
        if quality:
            warnings.append(f"Evidence: {quality}")
        if payload.get("paired_offhand_cleared"):
            warnings.append("Comparison includes a required paired off-hand change.")
        self.overlay.show_evaluation(item_name, verdict, reason, rows, warnings)
        self.hotkey_status.setText(f"{item_name}: {verdict}")

    def _on_evaluation_failed(self, message: str) -> None:
        self.overlay.show_error("Item check failed", message)
        self.hotkey_status.setText(message)

    def _toggle_hotkey(self, enabled: bool) -> None:
        self.settings.setValue("features/hotkey", enabled)
        if enabled:
            if not self.hotkey.start():
                self.hotkey_toggle.blockSignals(True)
                self.hotkey_toggle.setChecked(False)
                self.hotkey_toggle.blockSignals(False)
                self.settings.setValue("features/hotkey", False)
        else:
            self.hotkey.stop()

    def _set_hotkey_status(self, message: str) -> None:
        self.hotkey_status.setText(message)

    def _navigate(self, index: int) -> None:
        self.stack.setCurrentIndex(index)
        for i, button in enumerate(self.nav_buttons):
            button.setChecked(i == index)

    def _load_settings(self) -> None:
        self.pob_path = str(self.settings.value("engine/pob_path", "") or "")
        self.build_path = str(self.settings.value("engine/build_path", "") or "")
        self.hotkey_toggle.setChecked(str(self.settings.value("features/hotkey", "false")).lower() in {"true", "1", "yes"})
        self.compact_overlay.setChecked(str(self.settings.value("features/compact_overlay", "true")).lower() in {"true", "1", "yes"})

    def _save_settings(self) -> None:
        self.settings.setValue("features/compact_overlay", self.compact_overlay.isChecked())

    def closeEvent(self, event) -> None:  # noqa: N802 - Qt API name
        self.hotkey.stop()
        self.overlay.close()
        if self.pob_thread is not None and self.pob_thread.isRunning():
            if self.pob_worker is not None:
                self.pob_worker.abort()
            self.shutdown_requested.emit()
            self.pob_thread.wait(10000)
        super().closeEvent(event)
