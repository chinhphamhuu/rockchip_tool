from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QFrame,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QSizePolicy,
    QVBoxLayout,
    QWidget,
)

from gui.theme import COLORS
from gui.widgets.status_badge import StatusBadge


class InfoCard(QFrame):
    """White rounded card with a title and a caller-managed content layout."""

    def __init__(self, title: str | None = None) -> None:
        super().__init__()
        self.setObjectName("Card")
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)

        self.root_layout = QVBoxLayout(self)
        self.root_layout.setContentsMargins(18, 16, 18, 16)
        self.root_layout.setSpacing(14)

        if title:
            title_label = QLabel(title)
            title_label.setObjectName("CardTitle")
            self.root_layout.addWidget(title_label)

    def add_widget(self, widget: QWidget, stretch: int = 0) -> None:
        self.root_layout.addWidget(widget, stretch)

    def add_layout(self, layout, stretch: int = 0) -> None:
        self.root_layout.addLayout(layout, stretch)


class StepCard(QFrame):
    """Workflow step card with status and optional action button."""

    def __init__(
        self,
        number: int,
        title: str,
        description: str,
        status_text: str = "Chờ",
        status: str = "idle",
        action_text: str | None = None,
    ) -> None:
        super().__init__()
        self.setObjectName("Card")

        root = QHBoxLayout(self)
        root.setContentsMargins(16, 14, 16, 14)
        root.setSpacing(14)

        number_label = QLabel(str(number))
        number_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        number_label.setFixedSize(34, 34)
        number_label.setStyleSheet(
            f"""
            QLabel {{
                background: {COLORS["idle_soft"]};
                border-radius: 17px;
                font-weight: 700;
                color: {COLORS["text"]};
            }}
            """
        )
        root.addWidget(number_label)

        text_column = QVBoxLayout()
        text_column.setSpacing(5)
        title_label = QLabel(title)
        title_label.setObjectName("CardTitle")
        desc_label = QLabel(description)
        desc_label.setObjectName("MutedText")
        desc_label.setWordWrap(True)
        text_column.addWidget(title_label)
        text_column.addWidget(desc_label)
        root.addLayout(text_column, 1)

        right_column = QVBoxLayout()
        right_column.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
        self.badge = StatusBadge(status_text, status)
        right_column.addWidget(self.badge, 0, Qt.AlignmentFlag.AlignRight)
        if action_text:
            action = QPushButton(action_text)
            action.setCursor(Qt.CursorShape.PointingHandCursor)
            right_column.addWidget(action)
        root.addLayout(right_column)


class InfoCallout(QFrame):
    """Blue information callout matching the reference screens."""

    def __init__(self, title: str, body: str) -> None:
        super().__init__()
        self.setObjectName("InfoCallout")

        root = QHBoxLayout(self)
        root.setContentsMargins(14, 12, 14, 12)
        root.setSpacing(10)

        icon = QLabel("i")
        icon.setAlignment(Qt.AlignmentFlag.AlignCenter)
        icon.setFixedSize(24, 24)
        icon.setStyleSheet(
            f"""
            QLabel {{
                color: white;
                background: {COLORS["primary"]};
                border-radius: 12px;
                font-weight: 800;
            }}
            """
        )
        root.addWidget(icon, 0, Qt.AlignmentFlag.AlignTop)

        text_layout = QVBoxLayout()
        text_layout.setSpacing(4)
        title_label = QLabel(title)
        title_label.setStyleSheet(f"font-weight: 700; color: {COLORS['primary']};")
        body_label = QLabel(body)
        body_label.setObjectName("MutedText")
        body_label.setWordWrap(True)
        text_layout.addWidget(title_label)
        text_layout.addWidget(body_label)
        root.addLayout(text_layout, 1)
