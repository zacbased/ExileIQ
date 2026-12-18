"""Compact, non-focus-stealing always-on-top item result overlay."""
from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtGui import QCursor, QGuiApplication
from PySide6.QtWidgets import QFrame, QHBoxLayout, QLabel, QPushButton, QVBoxLayout, QWidget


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
        self.setMinimumWidth(350)
        self.setMaximumWidth(440)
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
        self.metrics = QLabel("")
        self.metrics.setObjectName("muted")
        self.metrics.setWordWrap(True)
        layout.addWidget(self.metrics)
        self.warning = QLabel("No automatic clipboard monitoring.")
        self.warning.setObjectName("muted")
        self.warning.setWordWrap(True)
        layout.addWidget(self.warning)
        outer = QVBoxLayout(self)
        outer.setContentsMargins(0, 0, 0, 0)
        outer.addWidget(panel)

    def _show(self) -> None:
        self.adjustSize()
        screen = QGuiApplication.screenAt(QCursor.pos()) or QGuiApplication.primaryScreen()
        if screen is not None:
            area = screen.availableGeometry()
            self.move(area.right() - self.width() - 24, area.bottom() - self.height() - 72)
        self.show()
        self.raise_()

    def show_checking(self, item_name: str) -> None:
        self.item_name.setText(item_name)
        self.verdict.setText("CHECKING…")
        self.explanation.setText("Running the real Path of Building 2 calculation.")
        self.metrics.setText("")
        self.warning.setText("Your game stays in the foreground.")
        self._show()

    def show_evaluation(self, item_name: str, verdict: str, explanation: str,
                        rows: list[str], warnings: list[str]) -> None:
        self.item_name.setText(item_name)
        self.verdict.setText(verdict.replace("_", " "))
        self.explanation.setText(explanation)
        self.metrics.setText("\n".join(rows) if rows else "No additional metric rows were available.")
        self.warning.setText(" · ".join(warnings) if warnings else "Measured by PoB2 · Build state restored.")
        self._show()

    def show_error(self, title: str, message: str) -> None:
        self.item_name.setText(title)
        self.verdict.setText("UNABLE TO CHECK")
        self.explanation.setText(message)
        self.metrics.setText("")
        self.warning.setText("No upgrade recommendation was made.")
        self._show()
