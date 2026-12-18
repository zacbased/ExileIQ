"""Compact always-on-top item result overlay."""
from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtGui import QCursor, QGuiApplication
from PySide6.QtWidgets import QFrame, QHBoxLayout, QLabel, QPushButton, QVBoxLayout, QWidget

from exileiq.models import ComparisonResult, ParsedItem


class ItemOverlay(QWidget):
    def __init__(self) -> None:
        flags = (
            Qt.WindowType.Tool
            | Qt.WindowType.WindowStaysOnTopHint
            | Qt.WindowType.WindowDoesNotAcceptFocus
        )
        super().__init__(None, flags)
        self.setAttribute(Qt.WidgetAttribute.WA_ShowWithoutActivating, True)
        self.setWindowTitle("ExileIQ Item Check")
        self.setMinimumWidth(340)
        self.setMaximumWidth(420)
        self.setStyleSheet("""
            QWidget { background: #101722; color: #edf3fb; font-family: 'Segoe UI'; }
            QFrame#panel { background: #172334; border: 1px solid #376da5; border-radius: 12px; }
            QLabel#brand { color: #79baff; font-weight: 800; letter-spacing: 1px; }
            QLabel#verdict { font-size: 19pt; font-weight: 800; }
            QLabel#muted { color: #a9b8ca; }
            QPushButton { background: #26364a; border: 0; border-radius: 6px; padding: 6px 10px; }
        """)
        panel = QFrame()
        panel.setObjectName("panel")
        layout = QVBoxLayout(panel)
        header = QHBoxLayout()
        brand = QLabel("EXILEIQ")
        brand.setObjectName("brand")
        header.addWidget(brand)
        header.addStretch(1)
        close = QPushButton("×")
        close.clicked.connect(self.hide)
        header.addWidget(close)
        layout.addLayout(header)
        self.item_name = QLabel("Waiting for item…")
        self.item_name.setWordWrap(True)
        self.item_name.setStyleSheet("font-size: 12pt; font-weight: 700;")
        layout.addWidget(self.item_name)
        self.verdict = QLabel("READY")
        self.verdict.setObjectName("verdict")
        layout.addWidget(self.verdict)
        self.explanation = QLabel("Hover an item and press Ctrl+Shift+I.")
        self.explanation.setObjectName("muted")
        self.explanation.setWordWrap(True)
        layout.addWidget(self.explanation)
        self.warning = QLabel("No automatic clipboard monitoring.")
        self.warning.setObjectName("muted")
        self.warning.setWordWrap(True)
        layout.addWidget(self.warning)
        outer = QVBoxLayout(self)
        outer.setContentsMargins(0, 0, 0, 0)
        outer.addWidget(panel)

    def show_result(self, item: ParsedItem, result: ComparisonResult) -> None:
        self.item_name.setText(item.display_name)
        self.verdict.setText(result.verdict)
        self.explanation.setText(result.explanation)
        warning_text = " · ".join(result.warnings) if result.warnings else "Item text captured once by your hotkey."
        self.warning.setText(warning_text)
        self.adjustSize()
        screen = QGuiApplication.screenAt(QCursor.pos()) or QGuiApplication.primaryScreen()
        if screen is not None:
            area = screen.availableGeometry()
            self.move(area.right() - self.width() - 24, area.bottom() - self.height() - 72)
        self.show()
        self.raise_()
