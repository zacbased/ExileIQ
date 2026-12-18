"""Initial desktop shell placeholder.

The PoB2 calculation engine is deliberately not connected in this scaffold.
"""
import sys
from PySide6.QtWidgets import QApplication, QLabel, QMainWindow

def main() -> int:
    app = QApplication(sys.argv)
    app.setApplicationName("ExileIQ")
    window = QMainWindow()
    window.setWindowTitle("ExileIQ — Path of Exile 2 Gear Optimizer")
    window.setMinimumSize(980, 680)
    label = QLabel(
        "ExileIQ\n\nProject scaffold is ready.\n"
        "PoB2 engine: NOT CONNECTED — no upgrade verdicts are calculated yet."
    )
    label.setStyleSheet("font-size: 22px; padding: 48px;")
    window.setCentralWidget(label)
    window.show()
    return app.exec()

if __name__ == "__main__":
    raise SystemExit(main())
