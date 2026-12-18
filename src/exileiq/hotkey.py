"""Opt-in Windows foreground-game hotkey and one-shot item capture.

The hotkey is manually invoked, checks the foreground window, sends one Ctrl+C
request, and reads the clipboard once. It never polls or watches the clipboard.
"""
from __future__ import annotations

import sys
from typing import Callable

from PySide6.QtCore import QObject, QTimer, Signal
from PySide6.QtGui import QGuiApplication

try:
    from pynput import keyboard
except ImportError:  # pragma: no cover - depends on optional runtime install
    keyboard = None


def foreground_window_title() -> str:
    if sys.platform != "win32":
        return ""
    import ctypes
    user32 = ctypes.windll.user32
    hwnd = user32.GetForegroundWindow()
    length = user32.GetWindowTextLengthW(hwnd)
    buffer = ctypes.create_unicode_buffer(length + 1)
    user32.GetWindowTextW(hwnd, buffer, length + 1)
    return buffer.value


class HotkeyService(QObject):
    item_captured = Signal(str)
    status_changed = Signal(str)

    def __init__(self, callback: Callable[[str], None] | None = None) -> None:
        super().__init__()
        self._listener = None
        self._callback = callback
        self._controller = keyboard.Controller() if keyboard else None

    @property
    def available(self) -> bool:
        return keyboard is not None and sys.platform == "win32"

    def start(self, shortcut: str = "<ctrl>+<shift>+i") -> bool:
        if not self.available:
            self.status_changed.emit("Global hotkey requires Windows and pynput.")
            return False
        if self._listener is not None:
            self.stop()
        self._listener = keyboard.GlobalHotKeys({shortcut: self._on_hotkey})
        self._listener.start()
        self.status_changed.emit("Hotkey active: Ctrl+Shift+I")
        return True

    def stop(self) -> None:
        if self._listener is not None:
            self._listener.stop()
            self._listener = None
        self.status_changed.emit("Hotkey stopped.")

    def _on_hotkey(self) -> None:
        title = foreground_window_title()
        normalized = title.casefold()
        if "path of exile" not in normalized:
            self.status_changed.emit("Open Path of Exile 2 and hover an item first.")
            return
        if self._controller is None:
            self.status_changed.emit("Keyboard capture is unavailable.")
            return
        # One manually-triggered game action: ask the game to copy the hovered item.
        self._controller.press(keyboard.Key.ctrl)
        self._controller.press("c")
        self._controller.release("c")
        self._controller.release(keyboard.Key.ctrl)
        QTimer.singleShot(180, self._read_clipboard_once)

    def _read_clipboard_once(self) -> None:
        clipboard = QGuiApplication.clipboard()
        text = clipboard.text()  # Exactly one clipboard read per manual hotkey press.
        self.item_captured.emit(text)
        if self._callback:
            self._callback(text)
