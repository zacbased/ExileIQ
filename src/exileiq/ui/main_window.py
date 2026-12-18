"""Polished desktop shell for ExileIQ.

This first UI milestone is intentionally honest: account authorization and
character synchronization are not wired up yet. Demo mode is visibly labeled.
"""
from __future__ import annotations

from PySide6.QtCore import Qt, QSettings
from PySide6.QtWidgets import (
    QCheckBox,
    QComboBox,
    QFrame,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QSizePolicy,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
)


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
QFrame#overlayPreview { background: rgba(12, 19, 29, 245); border: 1px solid #3a83cb; border-radius: 12px; }
"""

class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.settings = QSettings()
        self.setWindowTitle("ExileIQ")
        self.setMinimumSize(1080, 720)
        self.resize(1180, 780)
        self.setStyleSheet(DARK_STYLESHEET)
        self._build_ui()
        self._load_settings()

    def _build_ui(self) -> None:
        root = QWidget()
        root.setObjectName("root")
        layout = QHBoxLayout(root)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        sidebar = QFrame()
        sidebar.setObjectName("sidebar")
        sidebar.setFixedWidth(218)
        side = QVBoxLayout(sidebar)
        side.setContentsMargins(16, 24, 16, 20)
        brand = QLabel("EXILEIQ")
        brand.setStyleSheet("font-size: 20pt; font-weight: 800; letter-spacing: 2px; color: #75b7ff;")
        side.addWidget(brand)
        tagline = QLabel("POE2 COMPANION")
        tagline.setObjectName("eyebrow")
        side.addWidget(tagline)
        side.addSpacing(34)

        self.stack = QStackedWidget()
        pages = [
            ("Overview", self._overview_page()),
            ("Character", self._character_page()),
            ("Settings", self._settings_page()),
        ]
        self.nav_buttons: list[QPushButton] = []
        for index, (name, page) in enumerate(pages):
            button = QPushButton(name)
            button.setObjectName("nav")
            button.setCheckable(True)
            button.clicked.connect(lambda checked=False, i=index: self._navigate(i))
            side.addWidget(button)
            self.nav_buttons.append(button)
            self.stack.addWidget(page)
        side.addStretch(1)
        version = QLabel("EARLY DEVELOPMENT")
        version.setObjectName("muted")
        side.addWidget(version)

        layout.addWidget(sidebar)
        content = QWidget()
        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(30, 26, 30, 26)
        content_layout.addWidget(self.stack)
        layout.addWidget(content, 1)
        self.setCentralWidget(root)
        self._navigate(0)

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

    def _overview_page(self) -> QWidget:
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(0, 0, 0, 0)
        eyebrow = QLabel("YOUR POE2 COMPANION")
        eyebrow.setObjectName("eyebrow")
        layout.addWidget(eyebrow)
        title = QLabel("Welcome to ExileIQ")
        title.setObjectName("heading")
        layout.addWidget(title)
        intro = QLabel("A clearer way to understand your next gear upgrade.")
        intro.setObjectName("muted")
        layout.addWidget(intro)
        layout.addSpacing(18)

        banner = QFrame()
        banner.setObjectName("pill")
        banner_layout = QHBoxLayout(banner)
        banner_layout.setContentsMargins(14, 9, 14, 9)
        badge = QLabel("●  DEVELOPMENT MODE")
        badge.setObjectName("warning")
        note = QLabel("Account connection and real character sync are not available yet.")
        note.setObjectName("muted")
        banner_layout.addWidget(badge)
        banner_layout.addWidget(note, 1)
        layout.addWidget(banner)
        layout.addSpacing(16)

        connect_card, connect = self._card("Connect your Path of Exile account", "Sign in securely on the official GGG website. ExileIQ will never ask you for your game password.")
        connect_button = QPushButton("Connect Path of Exile")
        connect_button.setObjectName("primary")
        connect_button.clicked.connect(self._connection_unavailable)
        connect.addWidget(connect_button, 0, Qt.AlignmentFlag.AlignLeft)
        layout.addWidget(connect_card)

        row = QHBoxLayout()
        char_card, char = self._card("Selected character", "Your active comparison profile.")
        self.character_label = QLabel("No character connected")
        self.character_label.setStyleSheet("font-size: 15pt; font-weight: 700;")
        char.addWidget(self.character_label)
        self.sync_label = QLabel("Last sync: —")
        self.sync_label.setObjectName("muted")
        char.addWidget(self.sync_label)
        row.addWidget(char_card, 1)

        ready_card, ready = self._card("In-game item checker", "The compact overlay is the heart of ExileIQ.")
        ready_status = QLabel("NOT CONNECTED")
        ready_status.setStyleSheet("font-size: 15pt; font-weight: 700; color: #f0c36d;")
        ready.addWidget(ready_status)
        ready.addWidget(QLabel("Hotkey and comparison engine are coming in a later milestone."))
        row.addWidget(ready_card, 1)
        layout.addLayout(row)

        preview_card, preview = self._card("Overlay preview", "This is the intended compact in-game layout. Preview only — no real item calculations.")
        preview_frame = QFrame()
        preview_frame.setObjectName("overlayPreview")
        preview_frame.setMaximumWidth(500)
        preview_layout = QVBoxLayout(preview_frame)
        preview_layout.setContentsMargins(16, 12, 16, 12)
        preview_top = QHBoxLayout()
        verdict = QLabel("EXILEIQ  ·  ITEM CHECK")
        verdict.setStyleSheet("color: #79baff; font-weight: 700;")
        preview_top.addWidget(verdict)
        preview_top.addStretch(1)
        preview_top.addWidget(QLabel("DEMO"))
        preview_layout.addLayout(preview_top)
        preview_layout.addWidget(QLabel("Waiting for an item…"))
        preview_hint = QLabel("UPGRADE / DOWNGRADE / SIDEGRADE / UNCERTAIN")
        preview_hint.setObjectName("muted")
        preview_layout.addWidget(preview_hint)
        preview.addWidget(preview_frame)
        layout.addWidget(preview_card)
        layout.addStretch(1)
        return page

    def _character_page(self) -> QWidget:
        page = QWidget()
        layout = QVBoxLayout(page)
        title = QLabel("Character")
        title.setObjectName("heading")
        layout.addWidget(title)
        desc = QLabel("Connect your account to discover your Path of Exile 2 characters.")
        desc.setObjectName("muted")
        layout.addWidget(desc)
        card, box = self._card("Character selection", "Character data will be loaded from the supported GGG API after account authorization is available.")
        self.character_combo = QComboBox()
        self.character_combo.addItem("No characters available")
        self.character_combo.setEnabled(False)
        box.addWidget(self.character_combo)
        sync = QPushButton("Sync Character")
        sync.setObjectName("primary")
        sync.setEnabled(False)
        box.addWidget(sync, 0, Qt.AlignmentFlag.AlignLeft)
        layout.addWidget(card)
        layout.addStretch(1)
        return page

    def _settings_page(self) -> QWidget:
        page = QWidget()
        layout = QVBoxLayout(page)
        title = QLabel("Settings")
        title.setObjectName("heading")
        layout.addWidget(title)
        desc = QLabel("Keep the experience simple. Turn on additional tools only when you want them.")
        desc.setObjectName("muted")
        layout.addWidget(desc)
        card, box = self._card("Overlay", "The compact in-game comparison is the default experience.")
        self.compact_overlay = QCheckBox("Use compact overlay (recommended)")
        self.compact_overlay.setChecked(True)
        self.detailed_overlay = QCheckBox("Show detailed stats in the overlay")
        self.pin_overlay = QCheckBox("Keep overlay pinned after a comparison")
        box.addWidget(self.compact_overlay)
        box.addWidget(self.detailed_overlay)
        box.addWidget(self.pin_overlay)
        layout.addWidget(card)

        card2, box2 = self._card("Optional features", "These preferences are saved locally on this device.")
        self.history_toggle = QCheckBox("Save local item comparison history")
        self.history_toggle.setChecked(True)
        self.build_health_toggle = QCheckBox("Show build health panel in the dashboard")
        self.build_health_toggle.setChecked(True)
        self.background_refresh_toggle = QCheckBox("Refresh character in the background")
        self.sound_toggle = QCheckBox("Play a sound when an item check finishes")
        self.startup_toggle = QCheckBox("Start ExileIQ when Windows starts")
        for control in (self.history_toggle, self.build_health_toggle, self.background_refresh_toggle, self.sound_toggle, self.startup_toggle):
            box2.addWidget(control)
            control.toggled.connect(self._save_settings)
        layout.addWidget(card2)
        self.compact_overlay.toggled.connect(self._save_settings)
        self.detailed_overlay.toggled.connect(self._save_settings)
        self.pin_overlay.toggled.connect(self._save_settings)
        layout.addStretch(1)
        return page

    def _navigate(self, index: int) -> None:
        self.stack.setCurrentIndex(index)
        for i, button in enumerate(self.nav_buttons):
            button.setChecked(i == index)

    def _connection_unavailable(self) -> None:
        QMessageBox.information(
            self,
            "Account connection not available yet",
            "ExileIQ is being built against GGG's documented OAuth API. "
            "GGG is not currently accepting new application registrations, "
            "so real account sign-in cannot be enabled yet. This screen will "
            "activate when ExileIQ has its own approved application credentials.",
        )

    def _load_settings(self) -> None:
        controls = {
            "compact_overlay": self.compact_overlay,
            "detailed_overlay": self.detailed_overlay,
            "pin_overlay": self.pin_overlay,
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

    def _save_settings(self) -> None:
        controls = {
            "compact_overlay": self.compact_overlay,
            "detailed_overlay": self.detailed_overlay,
            "pin_overlay": self.pin_overlay,
            "history": self.history_toggle,
            "build_health": self.build_health_toggle,
            "background_refresh": self.background_refresh_toggle,
            "sound": self.sound_toggle,
            "startup": self.startup_toggle,
        }
        for key, control in controls.items():
            self.settings.setValue(f"features/{key}", control.isChecked())
