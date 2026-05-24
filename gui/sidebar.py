from __future__ import annotations

from PySide6.QtCore import QSize, Qt, Signal
from PySide6.QtWidgets import (
    QButtonGroup,
    QFrame,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QStyle,
    QVBoxLayout,
    QWidget,
)


class Sidebar(QWidget):
    current_changed = Signal(int)

    def __init__(self, labels: list[str]) -> None:
        super().__init__()
        self.setObjectName("Sidebar")
        self.setFixedWidth(300)
        self.buttons: list[QPushButton] = []
        self.group = QButtonGroup(self)
        self.group.setExclusive(True)

        root = QVBoxLayout(self)
        root.setContentsMargins(18, 22, 18, 18)
        root.setSpacing(8)

        style = self.style()
        icons = [
            QStyle.StandardPixmap.SP_ComputerIcon,
            QStyle.StandardPixmap.SP_DirIcon,
            QStyle.StandardPixmap.SP_FileDialogDetailedView,
            QStyle.StandardPixmap.SP_FileDialogContentsView,
            QStyle.StandardPixmap.SP_DirOpenIcon,
            QStyle.StandardPixmap.SP_DialogApplyButton,
            QStyle.StandardPixmap.SP_FileDialogListView,
            QStyle.StandardPixmap.SP_DriveHDIcon,
            QStyle.StandardPixmap.SP_DialogYesButton,
        ]

        for index, label in enumerate(labels):
            button = QPushButton(style.standardIcon(icons[index]), label)
            button.setObjectName("SidebarButton")
            button.setCheckable(True)
            button.setCursor(Qt.CursorShape.PointingHandCursor)
            button.setIconSize(QSize(26, 26))
            button.setFixedHeight(54)
            button.clicked.connect(lambda checked=False, idx=index: self.select(idx))
            self.group.addButton(button, index)
            self.buttons.append(button)
            root.addWidget(button)

        root.addStretch(1)
        root.addWidget(self._build_footer())

    def select(self, index: int) -> None:
        if not 0 <= index < len(self.buttons):
            return
        self.buttons[index].setChecked(True)
        self.current_changed.emit(index)

    def _build_footer(self) -> QWidget:
        footer = QWidget()
        layout = QVBoxLayout(footer)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(12)

        icon_row = QHBoxLayout()
        icon_row.setSpacing(18)
        for icon in (
            QStyle.StandardPixmap.SP_DesktopIcon,
            QStyle.StandardPixmap.SP_MessageBoxQuestion,
            QStyle.StandardPixmap.SP_MessageBoxInformation,
        ):
            button = QPushButton(self.style().standardIcon(icon), "")
            button.setObjectName("ToolButton")
            button.setCursor(Qt.CursorShape.PointingHandCursor)
            icon_row.addWidget(button)
        icon_row.addStretch(1)
        layout.addLayout(icon_row)

        line = QFrame()
        line.setFrameShape(QFrame.Shape.HLine)
        line.setFrameShadow(QFrame.Shadow.Plain)
        layout.addWidget(line)

        version = QLabel("v1.0.0")
        version.setObjectName("AppVersion")
        layout.addWidget(version)
        return footer
