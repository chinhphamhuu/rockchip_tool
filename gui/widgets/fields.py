from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QFileDialog,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


class ToolPathField(QWidget):
    """Labeled path input with a browse button."""

    def __init__(
        self,
        label: str,
        value: str = "",
        hint: str | None = None,
        browse_mode: str = "file",
    ) -> None:
        super().__init__()
        self.browse_mode = browse_mode

        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(7)

        label_row = QHBoxLayout()
        label_row.setSpacing(6)
        title = QLabel(label)
        title.setObjectName("SectionLabel")
        label_row.addWidget(title)
        if hint:
            hint_label = QLabel(hint)
            hint_label.setObjectName("MutedText")
            label_row.addWidget(hint_label)
        help_dot = QLabel("?")
        help_dot.setObjectName("HelpDot")
        help_dot.setAlignment(Qt.AlignmentFlag.AlignCenter)
        label_row.addWidget(help_dot)
        label_row.addStretch(1)
        root.addLayout(label_row)

        input_row = QHBoxLayout()
        input_row.setSpacing(10)
        self.line_edit = QLineEdit(value)
        self.browse_button = QPushButton("Duyệt...")
        self.browse_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.browse_button.clicked.connect(self._browse)
        input_row.addWidget(self.line_edit, 1)
        input_row.addWidget(self.browse_button)
        root.addLayout(input_row)

    def text(self) -> str:
        return self.line_edit.text()

    def _browse(self) -> None:
        if self.browse_mode == "directory":
            selected = QFileDialog.getExistingDirectory(self, "Chọn thư mục")
        else:
            selected, _ = QFileDialog.getOpenFileName(self, "Chọn công cụ")
        if selected:
            self.line_edit.setText(selected)
