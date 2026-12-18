"""Friendly desktop dashboard for ExileIQ.

The app uses a clearly labeled local demo provider until GGG grants ExileIQ
its own OAuth registration. No sample character is represented as real data.
"""
from __future__ import annotations

from PySide6.QtCore import Qt, QSettings
from PySide6.QtWidgets import (
    QCheckBox, QComboBox, QFrame, QHBoxLayout, QLabel, QMainWindow,
    QMessageBox, QPushButton, QStackedWidget, QVBoxLayout, QWidget,
)

from exileiq.comparison import ComparisonEngine
from exileiq.hotkey import HotkeyService
from exileiq.item_parser import parse_item_text
from exileiq.overlay import ItemOverlay
from exileiq.providers.demo import DemoCharacterProvider
from exileiq.snapshot_store import SnapshotStore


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
QComboBox { background: #111a25; border: 1px solid #33465e; border-radius: 7px; padding: 8px; }
QCheckBox { spacing: 10px; padding: 7px 2px; }
QCheckBox::indicator { width: 17px; height: 17px; }
QFrame#pill { background: #382d1b; border: 1px solid #6b542b; border-radius: 9px; }
QLabel#warning { color: #f3c879; }
"""


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.settings = QSettings()
        self.demo_provider = DemoCharacterProvider()
        self.snapshot_store = SnapshotStore()
        self.comparison_engine = ComparisonEngine()
        self.snapshot = None
        self.overlay = ItemOverlay()
        self.hotkey = HotkeyService()
        self.hotkey.item_captured.connect(self._on_item_captured)
        self.hotkey.status_changed.connect(self._set_hotkey_status)

        self.setWindowTitle("ExileIQ")
        self.setMinimumSize(980, 680)
        self.resize(1160, 760)
        self.setStyleSheet(DARK_STYLESHEET)
        self._build_ui()
        self._load_settings()
        self._restore_saved_snapshot()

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
        sidebar.setFixedWidth(210)
        side = QVBoxLayout(sidebar)
        side.setContentsMargins(16, 24, 16, 20)
        brand = QLabel("EXILEIQ")
        brand.setStyleSheet("font-size: 20pt; font-weight: 800; letter-spacing: 2px; color: #75b7ff;")
        side.addWidget(brand)
        tagline = QLabel("POE2 COMPANION")
        tagline.setObjectName("eyebrow")
        side.addWidget(tagline)
        side.addSpacing(32)

        self.stack = QStackedWidget()
        pages = [("Overview", self._overview_page()), ("Character", self._character_page()), ("Settings", self._settings_page())]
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
        foot = QLabel("INDEPENDENT FAN PROJECT\nNot affiliated with GGG.")
        foot.setObjectName("muted")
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
        title = QLabel("Welcome to ExileIQ")
        title.setObjectName("heading")
        layout.addWidget(title)
        intro = QLabel("A quick, clear answer to the question: is this item better for my character?")
        intro.setObjectName("muted")
        layout.addWidget(intro)
        layout.addSpacing(14)

        banner, banner_box = self._card("Account connection is not enabled yet",
            "GGG is currently unable to process new OAuth application registrations. ExileIQ will only enable real sign-in after it receives its own approved client.")
        banner_box.addWidget(QLabel("You can explore the interface with clearly labeled demo characters. Demo data never produces real upgrade verdicts."))
        layout.addWidget(banner)

        actions = QHBoxLayout()
        demo_card, demo_box = self._card("Try ExileIQ", "Explore the character dashboard and item-capture workflow with sample data.")
        demo_button = QPushButton("Load demo characters")
        demo_button.setObjectName("primary")
        demo_button.clicked.connect(self._load_demo_characters)
        demo_box.addWidget(demo_button, 0, Qt.AlignmentFlag.AlignLeft)
        actions.addWidget(demo_card, 1)

        status_card, status_box = self._card("In-game item checker", "Compact overlay is the primary experience.")
        self.readiness_label = QLabel("NOT CONFIGURED")
        self.readiness_label.setStyleSheet("font-size: 15pt; font-weight: 700; color: #f0c36d;")
        status_box.addWidget(self.readiness_label)
        self.hotkey_status = QLabel("Enable the item hotkey in Settings when you're ready.")
        self.hotkey_status.setObjectName("muted")
        self.hotkey_status.setWordWrap(True)
        status_box.addWidget(self.hotkey_status)
        actions.addWidget(status_card, 1)
        layout.addLayout(actions)

        preview, preview_box = self._card("What the in-game result looks like", "The compact overlay stays out of the way. Results remain UNCERTAIN until a real calculation engine is connected.")
        preview_frame = QFrame()
        preview_frame.setObjectName("hero")
        preview_layout = QVBoxLayout(preview_frame)
        top = QHBoxLayout()
        label = QLabel("EXILEIQ  ·  ITEM CHECK")
        label.setStyleSheet("color: #79baff; font-weight: 700;")
        top.addWidget(label)
        top.addStretch(1)
        top.addWidget(QLabel("PREVIEW"))
        preview_layout.addLayout(top)
        preview_layout.addWidget(QLabel("Waiting for an item…"))
        preview_layout.addWidget(QLabel("UPGRADE  /  DOWNGRADE  /  SIDEGRADE  /  UNCERTAIN"))
        preview_box.addWidget(preview_frame)
        layout.addWidget(preview)
        layout.addStretch(1)
        return page

    def _character_page(self) -> QWidget:
        page = QWidget()
        layout = QVBoxLayout(page)
        title = QLabel("Your character")
        title.setObjectName("heading")
        layout.addWidget(title)
        desc = QLabel("Choose a profile, then sync its latest available data.")
        desc.setObjectName("muted")
        layout.addWidget(desc)
        card, box = self._card("Character selection", "Demo profiles are sample data. Account-backed characters will appear here after official GGG authorization becomes available.")
        self.character_combo = QComboBox()
        self.character_combo.addItem("Load demo characters first")
        box.addWidget(self.character_combo)
        self.sync_button = QPushButton("Sync selected character")
        self.sync_button.setObjectName("primary")
        self.sync_button.setEnabled(False)
        self.sync_button.clicked.connect(self._sync_selected_character)
        box.addWidget(self.sync_button, 0, Qt.AlignmentFlag.AlignLeft)
        self.character_status = QLabel("No character selected.")
        self.character_status.setObjectName("muted")
        self.character_status.setWordWrap(True)
        box.addWidget(self.character_status)
        layout.addWidget(card)
        self.coverage_card, coverage = self._card("Data coverage", "Fields that are not supplied by the provider remain unavailable; ExileIQ does not invent missing stats.")
        self.coverage_label = QLabel("No snapshot loaded.")
        self.coverage_label.setWordWrap(True)
        coverage.addWidget(self.coverage_label)
        layout.addWidget(self.coverage_card)
        layout.addStretch(1)
        return page

    def _settings_page(self) -> QWidget:
        page = QWidget()
        layout = QVBoxLayout(page)
        title = QLabel("Settings")
        title.setObjectName("heading")
        layout.addWidget(title)
        desc = QLabel("Start simple. Turn on extra features only when you want them.")
        desc.setObjectName("muted")
        layout.addWidget(desc)

        overlay_card, overlay = self._card("In-game overlay", "Compact mode is recommended. When enabled, ExileIQ reads the clipboard once after your manual hotkey press while PoE2 is the foreground window.")
        self.compact_overlay = QCheckBox("Use compact overlay")
        self.compact_overlay.setChecked(True)
        self.detailed_overlay = QCheckBox("Show detailed stats when available (planned)")
        self.pin_overlay = QCheckBox("Keep the result pinned until I dismiss it (planned)")
        self.hotkey_toggle = QCheckBox("Enable global item-check hotkey (Ctrl+Shift+I)")
        self.hotkey_toggle.setChecked(False)
        for control in (self.compact_overlay, self.detailed_overlay, self.pin_overlay, self.hotkey_toggle):
            overlay.addWidget(control)
            control.toggled.connect(self._save_settings)
        layout.addWidget(overlay_card)

        optional_card, optional = self._card("Optional features", "Preferences are stored locally on this PC.")
        self.history_toggle = QCheckBox("Save local item-check history (planned)")
        self.history_toggle.setChecked(False)
        self.build_health_toggle = QCheckBox("Show build health on the dashboard (planned)")
        self.build_health_toggle.setChecked(False)
        self.background_refresh_toggle = QCheckBox("Refresh character in the background (future feature)")
        self.sound_toggle = QCheckBox("Play a sound when an item check finishes (planned)")
        self.startup_toggle = QCheckBox("Start ExileIQ when Windows starts (future feature)")
        for control in (self.history_toggle, self.build_health_toggle, self.background_refresh_toggle, self.sound_toggle, self.startup_toggle):
            optional.addWidget(control)
            control.toggled.connect(self._save_settings)
        layout.addWidget(optional_card)
        self.hotkey_toggle.toggled.connect(self._toggle_hotkey)
        layout.addStretch(1)
        return page

    def _restore_saved_snapshot(self) -> None:
        self.snapshot = self.snapshot_store.load()
        if self.snapshot is None:
            return
        character = self.snapshot.character
        if character.is_demo:
            self._load_demo_characters()
            index = self.character_combo.findData(character.id)
            if index >= 0:
                self.character_combo.setCurrentIndex(index)
            self.character_status.setText(
                f"{character.name} · {character.class_name} · Level {character.level}\\n"
                f"League: {character.league} · Source: DEMO DATA\\nLast synced: {self.snapshot.synced_at}"
            )
            available = ", ".join(self.snapshot.available_fields) or "None"
            unavailable = ", ".join(self.snapshot.unavailable_fields) or "None"
            self.coverage_label.setText(f"Available: {available}\\nUnavailable: {unavailable}")
            self.readiness_label.setText("DEMO PROFILE RESTORED")

    def _load_demo_characters(self) -> None:
        characters = self.demo_provider.list_characters()
        self.character_combo.clear()
        for character in characters:
            self.character_combo.addItem(
                f"{character.name}  ·  {character.class_name} · Lv. {character.level} · DEMO",
                character.id,
            )
        self.sync_button.setEnabled(True)
        self.character_status.setText("Demo profiles loaded. Choose one and sync to explore the workflow.")
        self._navigate(1)

    def _sync_selected_character(self) -> None:
        character_id = self.character_combo.currentData()
        if not character_id:
            return
        try:
            self.snapshot = self.demo_provider.sync_character(character_id)
            self.snapshot_store.save(self.snapshot)
        except (ValueError, OSError) as exc:
            QMessageBox.warning(self, "Couldn't sync character", str(exc))
            return
        character = self.snapshot.character
        self.character_status.setText(
            f"{character.name} · {character.class_name} · Level {character.level}\n"
            f"League: {character.league} · Source: DEMO DATA\nLast synced: {self.snapshot.synced_at}"
        )
        available = ", ".join(self.snapshot.available_fields) or "None"
        unavailable = ", ".join(self.snapshot.unavailable_fields) or "None"
        self.coverage_label.setText(f"Available: {available}\nUnavailable: {unavailable}")
        self.readiness_label.setText("DEMO PROFILE LOADED")
        self.hotkey_status.setText("Enable the hotkey in Settings to test item capture. No real upgrade calculations are performed.")
        self._navigate(1)

    def _toggle_hotkey(self, enabled: bool) -> None:
        self._save_settings()
        if enabled:
            if not self.hotkey.start():
                self.hotkey_toggle.blockSignals(True)
                self.hotkey_toggle.setChecked(False)
                self.hotkey_toggle.blockSignals(False)
                self._save_settings()
        else:
            self.hotkey.stop()

    def _set_hotkey_status(self, message: str) -> None:
        self.hotkey_status.setText(message)

    def _on_item_captured(self, text: str) -> None:
        try:
            item = parse_item_text(text)
        except ValueError as exc:
            self.hotkey_status.setText(str(exc))
            return
        result = self.comparison_engine.compare(item, self.snapshot)
        self.overlay.show_result(item, result)
        self.hotkey_status.setText(f"Captured: {item.display_name} · Result: {result.verdict}")

    def _navigate(self, index: int) -> None:
        self.stack.setCurrentIndex(index)
        for i, button in enumerate(self.nav_buttons):
            button.setChecked(i == index)

    def _load_settings(self) -> None:
        controls = {
            "compact_overlay": self.compact_overlay,
            "detailed_overlay": self.detailed_overlay,
            "pin_overlay": self.pin_overlay,
            "hotkey": self.hotkey_toggle,
            "history": self.history_toggle,
            "build_health": self.build_health_toggle,
            "background_refresh": self.background_refresh_toggle,
            "sound": self.sound_toggle,
            "startup": self.startup_toggle,
        }
        for key, control in controls.items():
            value = self.settings.value(f"features/{key}")
            if value is not None:
                control.setChecked(str(value).lower() in {"true", "1", "yes"})
        if self.hotkey_toggle.isChecked():
            self._toggle_hotkey(True)

    def _save_settings(self) -> None:
        controls = {
            "compact_overlay": self.compact_overlay,
            "detailed_overlay": self.detailed_overlay,
            "pin_overlay": self.pin_overlay,
            "hotkey": self.hotkey_toggle,
            "history": self.history_toggle,
            "build_health": self.build_health_toggle,
            "background_refresh": self.background_refresh_toggle,
            "sound": self.sound_toggle,
            "startup": self.startup_toggle,
        }
        for key, control in controls.items():
            self.settings.setValue(f"features/{key}", control.isChecked())

    def closeEvent(self, event) -> None:  # noqa: N802 - Qt API name
        self.hotkey.stop()
        self.overlay.close()
        super().closeEvent(event)
