"""Dedicated Qt thread for the persistent Path of Building worker."""
from __future__ import annotations

from pathlib import Path
from typing import Any

from PySide6.QtCore import QObject, Signal, Slot

from exileiq.pob_runtime import Pob2Runtime


class PobWorker(QObject):
    ready = Signal(dict)
    failed = Signal(str)
    evaluation_finished = Signal(dict)
    evaluation_failed = Signal(str)
    build_refresh_finished = Signal(dict)
    build_refresh_failed = Signal(str)
    finished = Signal()

    def __init__(self) -> None:
        super().__init__()
        self.runtime: Pob2Runtime | None = None

    @Slot(str, str)
    def initialize(self, pob_path: str, build_path: str) -> None:
        try:
            self.runtime = Pob2Runtime(Path(pob_path), Path(build_path))
            info = self.runtime.start()
            self.ready.emit(info)
        except Exception as exc:
            if self.runtime is not None:
                try:
                    self.runtime.shutdown()
                except Exception:
                    pass
                self.runtime = None
            self.failed.emit(f"{type(exc).__name__}: {exc}")
            self.finished.emit()

    @Slot()
    def refresh_build(self) -> None:
        if self.runtime is None:
            self.build_refresh_failed.emit("The PoB2 engine is not ready. Load a build first.")
            return
        try:
            info = self.runtime.refresh_build()
            self.build_refresh_finished.emit(info)
        except Exception as exc:
            self.build_refresh_failed.emit(f"{type(exc).__name__}: {exc}")

    @Slot(str)
    def evaluate(self, item_text: str) -> None:
        if self.runtime is None:
            self.evaluation_failed.emit("The PoB2 engine is not ready. Select a PoB2 build first.")
            return
        try:
            result: dict[str, Any] = self.runtime.evaluate(item_text)
            self.evaluation_finished.emit(result)
        except Exception as exc:
            self.evaluation_failed.emit(f"{type(exc).__name__}: {exc}")

    def abort(self) -> None:
        """Thread-safe emergency stop used when the desktop app is closing."""
        if self.runtime is not None and self.runtime.engine is not None:
            self.runtime.engine.kill()

    @Slot()
    def shutdown(self) -> None:
        try:
            if self.runtime is not None:
                self.runtime.shutdown()
        finally:
            self.runtime = None
            self.finished.emit()
