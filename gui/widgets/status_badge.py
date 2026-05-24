from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QLabel

from gui.theme import COLORS


class StatusBadge(QLabel):
    """Compact colored status pill used across workflow cards."""

    STATUS_COLORS = {
        "ok": (COLORS["ok"], COLORS["ok_soft"]),
        "success": (COLORS["ok"], COLORS["ok_soft"]),
        "warn": (COLORS["warning"], COLORS["warning_soft"]),
        "warning": (COLORS["warning"], COLORS["warning_soft"]),
        "error": (COLORS["error"], COLORS["error_soft"]),
        "running": (COLORS["primary"], COLORS["primary_soft"]),
        "idle": (COLORS["idle"], COLORS["idle_soft"]),
    }

    def __init__(self, text: str, status: str = "idle") -> None:
        super().__init__(text)
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.setMinimumWidth(58)
        self.setFixedHeight(25)
        self.set_status(text, status)

    def set_status(self, text: str, status: str) -> None:
        color, background = self.STATUS_COLORS.get(status, self.STATUS_COLORS["idle"])
        self.setText(text)
        self.setStyleSheet(
            f"""
            QLabel {{
                color: {color};
                background: {background};
                border-radius: 6px;
                padding: 3px 10px;
                font-weight: 700;
                font-size: 12px;
            }}
            """
        )
