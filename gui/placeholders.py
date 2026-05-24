from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QLabel, QPushButton, QVBoxLayout, QWidget

from gui.widgets import InfoCard, StepCard


class PlaceholderTab(QWidget):
    """Minimal placeholder for tabs outside the current implementation task."""

    def __init__(self, title: str, subtitle: str) -> None:
        super().__init__()
        root = QVBoxLayout(self)
        root.setContentsMargins(34, 28, 34, 18)
        root.setSpacing(22)

        page_title = QLabel(title)
        page_title.setObjectName("PageTitle")
        page_subtitle = QLabel(subtitle)
        page_subtitle.setObjectName("PageSubtitle")

        root.addWidget(page_title)
        root.addWidget(page_subtitle)

        card = InfoCard()
        card.add_widget(
            StepCard(
                1,
                "Chờ task triển khai",
                "Màn hình này được giữ đúng vị trí trong sidebar và sẽ được implement ở bước riêng.",
                "Chờ",
                "idle",
            )
        )
        root.addWidget(card)
        root.addStretch(1)

        disabled_button = QPushButton("Chưa chạy")
        disabled_button.setEnabled(False)
        root.addWidget(disabled_button, 0, Qt.AlignmentFlag.AlignLeft)
