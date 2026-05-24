from __future__ import annotations

from datetime import datetime
from html import escape

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QFrame,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QSizePolicy,
    QTextEdit,
    QVBoxLayout,
)

from gui.theme import COLORS


class LogPanel(QFrame):
    """Shared realtime-style log panel for all tabs."""

    LEVEL_COLORS = {
        "info": COLORS["text"],
        "success": COLORS["ok"],
        "warn": COLORS["warning"],
        "warning": COLORS["warning"],
        "error": COLORS["error"],
        "running": COLORS["primary"],
    }

    def __init__(self) -> None:
        super().__init__()
        self.setObjectName("LogPanel")
        self.setMinimumHeight(205)
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)

        root = QVBoxLayout(self)
        root.setContentsMargins(14, 10, 14, 10)
        root.setSpacing(8)

        header = QHBoxLayout()
        title = QLabel("Nhật ký")
        title.setObjectName("CardTitle")
        suffix = QLabel("(realtime)")
        suffix.setObjectName("MutedText")

        title_row = QHBoxLayout()
        title_row.setSpacing(6)
        title_row.addWidget(title)
        title_row.addWidget(suffix)
        title_row.addStretch(1)

        self.clear_button = QPushButton("Xóa log")
        self.clear_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.clear_button.clicked.connect(self.clear)

        header.addLayout(title_row)
        header.addStretch(1)
        header.addWidget(self.clear_button)
        root.addLayout(header)

        self.editor = QTextEdit()
        self.editor.setObjectName("LogText")
        self.editor.setReadOnly(True)
        self.editor.setMinimumHeight(145)
        root.addWidget(self.editor)

    def append_line(
        self,
        message: str,
        level: str = "info",
        timestamp: str | None = None,
    ) -> None:
        timestamp = timestamp or datetime.now().strftime("%H:%M:%S")
        color = self.LEVEL_COLORS.get(level, COLORS["text"])
        safe_prefix = escape(f"[{timestamp}]")
        safe_message = escape(message)
        self.editor.append(
            f'<span style="color:{COLORS["muted"]};">{safe_prefix}</span> '
            f'<span style="color:{color};">{safe_message}</span>'
        )
        scrollbar = self.editor.verticalScrollBar()
        scrollbar.setValue(scrollbar.maximum())

    def seed(self, lines: list[tuple[str, str, str]]) -> None:
        self.clear()
        for timestamp, level, message in lines:
            self.append_line(message=message, level=level, timestamp=timestamp)

    def clear(self) -> None:
        self.editor.clear()
