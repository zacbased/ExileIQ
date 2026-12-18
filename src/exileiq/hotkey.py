"""Opt-in Windows foreground-game hotkey and one-shot item capture.

A manual hotkey checks the foreground title, sends one Ctrl+C request to the
game, and reads clipboard text once only if Windows reports it changed.
"""
from __future__ import annotations

import ctypes
import sys

from PySide6.QtCore import QObject, QTimer, Signal
from PySide6.QtGui import QGuiApplication

try:
    from pynput import keyboard
except ImportError:  # pragma: no cover - optional runtime dependency
    keyboard = None


def foreground_window_title() -> str:
    if sys.platform != "win32":
        return ""
    user32 = ctypes.windll.user32
    hwnd = user32.GetForegroundWindow()
    length = user32.GetWindowTextLengthW(hwnd)
    buffer = ctypes.create_unicode_buffer(length + 1)
    user32.GetWindowTextW(hwnd, buffer, length + 1)
    return buffer.value


def clipboard_sequence_number() -> int:
    """Return Windows clipboard change metadata without reading clipboard text."""
    if sys.platform != "win32":
        return 0
    return int(ctypes.windll.user32.GetClipboardSequenceNumber())


class HotkeyService(QObject):
    item_captured = Signal(str)
    status_changed = Signal(str)
    capture_requested = Signal(int)

    def __init__(self) -> None:
        super().__init__()
        self._listener = None
        self._controller = keyboard.Controller() if keyboard else None
        self.capture_requested.connect(self._read_clipboard_after_game_copy)

    @property
    def available(self) -> bool:
        return keyboard is not None and sys.platform == "win32"

    def start(self, shortcut: str = "<ctrl>+<shift>+i") -> bool:
        if not self.available:
            self.status_changed.emit("The global item hotkey is available on Windows only.")
            return False
        if self._listener is not None:
            self.stop()
        try:
            self._listener = keyboard.GlobalHotKeys({shortcut: self._on_hotkey})
            self._listener.start()
        except Exception as exc:  # OS permissions and hook conflicts vary by machine.
            self._listener = None
            self.status_changed.emit(f"Couldn't start the hotkey: {exc}")
            return False
        self.status_changed.emit("Hotkey active: Ctrl+Shift+I")
        return True

    def stop(self) -> None:
        if self._listener is not None:
            self._listener.stop()
            self._listener = None
        self.status_changed.emit("Hotkey stopped.")

    def _on_hotkey(self) -> None:
        title = foreground_window_title().casefold()
        if "path of exile 2" not in title:
            self.status_changed.emit("Open Path of Exile 2 and hover an item first.")
            return
        if self._controller is None:
            self.status_changed.emit("Keyboard capture is unavailable.")
            return
        sequence_before = clipboard_sequence_number()
        # One manually-triggered game action: request the hovered item text.
        try:
            self._controller.press(keyboard.Key.ctrl)
            self._controller.press("c")
        finally:
            self._controller.release("c")
            self._controller.release(keyboard.Key.ctrl)
        self.capture_requested.emit(sequence_before)

    def _read_clipboard_after_game_copy(self, sequence_before: int) -> None:
        QTimer.singleShot(180, lambda: self._read_clipboard_once(sequence_before))

    def _read_clipboard_once(self, sequence_before: int) -> None:
        if "path of exile 2" not in foreground_window_title().casefold():
            self.item_captured.emit("")
            self.status_changed.emit("Path of Exile 2 is no longer the foreground window; clipboard was not read.")
            return
        if clipboard_sequence_number() == sequence_before:
            self.item_captured.emit("")
            self.status_changed.emit("The game did not copy an item. Hover an item and try again.")
            return
        text = QGuiApplication.clipboard().text()  # One content read per manual hotkey press.
        self.item_captured.emit(text)
