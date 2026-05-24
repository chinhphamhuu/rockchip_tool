from __future__ import annotations

from PySide6.QtWidgets import QTextEdit


class CommandPreviewBox(QTextEdit):
    """Read-only monospace box for command previews."""

    def __init__(self, text: str = "") -> None:
        super().__init__(text)
        self.setObjectName("CommandPreview")
        self.setReadOnly(True)
        self.setMinimumHeight(100)
