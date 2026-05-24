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
from gui.widgets import InfoCallout, InfoCard, LogPanel, StatusBadge, ToolPathField


class SetupTab(QWidget):
    """Setup screen implemented with mock environment data."""

    TOOL_ROWS = [
        ("WSL", "OK", "ok", "WSL", "#4F6B85"),
        ("Ubuntu-24.04", "OK", "ok", "U", "#E95420"),
        ("Python 3", "OK", "ok", "PY", "#3776AB"),
        ("afptool-rs", "OK", "ok", "AF", "#2CB1BC"),
        ("simg2img", "OK", "ok", "SI", "#4096FF"),
        ("img2simg", "OK", "ok", "IS", "#4096FF"),
        ("lpunpack", "Chưa cấu hình", "warn", "LP", "#22A65A"),
        ("lpmake", "OK", "ok", "LM", "#22A65A"),
        ("lpdump", "OK", "ok", "LD", "#35A853"),
        ("debugfs", "OK", "ok", "DF", "#344054"),
        ("e2fsck", "OK", "ok", "E2", "#A855F7"),
        ("resize2fs", "OK", "ok", "RZ", "#A855F7"),
        ("avbtool.py", "Chưa cấu hình", "warn", "AV", "#2563EB"),
    ]

    MOCK_LOGS = [
        ("10:24:15", "info", "Đang quét môi trường..."),
        ("10:24:16", "success", "✓ WSL: OK (WSL 2 - Ubuntu-24.04)"),
        ("10:24:17", "success", "✓ Python 3: OK (Python 3.12.3)"),
        ("10:24:18", "success", "✓ simg2img: OK (Found: /usr/bin/simg2img)"),
        ("10:24:19", "warn", "⚠ lpunpack: Chưa cấu hình (cần chỉ định đường dẫn)"),
        ("10:24:20", "success", "✓ lpmake: OK (Found: /usr/local/bin/lpmake)"),
        ("10:24:21", "success", "✓ e2fsck: OK (e2fsprogs 1.47.0)"),
        ("10:24:21", "info", "Quét môi trường hoàn tất."),
    ]

    def __init__(self, log_panel: LogPanel) -> None:
        super().__init__()
        self.log_panel = log_panel

        root = QVBoxLayout(self)
        root.setContentsMargins(34, 28, 34, 18)
        root.setSpacing(24)

        root.addLayout(self._build_header())
        content = QHBoxLayout()
        content.setSpacing(20)
        content.addWidget(self._build_wsl_card(), 1)
        content.addWidget(self._build_tool_path_card(), 1)
        root.addLayout(content, 1)

    def seed_logs(self) -> None:
        self.log_panel.seed(self.MOCK_LOGS)

    def _build_header(self) -> QHBoxLayout:
        header = QHBoxLayout()
        title_column = QVBoxLayout()
        title_column.setSpacing(6)

        title = QLabel("Thiết lập môi trường")
        title.setObjectName("PageTitle")
        subtitle = QLabel("Kiểm tra và cấu hình các công cụ cần thiết để xử lý ROM Rockchip.")
        subtitle.setObjectName("PageSubtitle")
        title_column.addWidget(title)
        title_column.addWidget(subtitle)

        scan_button = QPushButton("Quét môi trường")
        scan_button.setCursor(Qt.CursorShape.PointingHandCursor)
        scan_button.clicked.connect(self._scan_mock_environment)

        header.addLayout(title_column, 1)
        header.addWidget(scan_button, 0, Qt.AlignmentFlag.AlignTop)
        return header

    def _build_wsl_card(self) -> InfoCard:
        card = InfoCard("Kiểm tra WSL")
        card.setMinimumWidth(500)

        rows = QVBoxLayout()
        rows.setContentsMargins(0, 0, 0, 0)
        rows.setSpacing(0)
        for name, text, status, icon_text, color in self.TOOL_ROWS:
            rows.addWidget(self._build_tool_row(name, text, status, icon_text, color))
        card.add_layout(rows)

        actions = QHBoxLayout()
        actions.setSpacing(10)
        install_button = QPushButton("Cài dependency cơ bản")
        install_button.setObjectName("PrimaryButton")
        install_button.setCursor(Qt.CursorShape.PointingHandCursor)
        install_button.clicked.connect(self._install_mock_dependencies)
        report_button = QPushButton("Xuất báo cáo")
        report_button.setCursor(Qt.CursorShape.PointingHandCursor)
        report_button.clicked.connect(
            lambda: self.log_panel.append_line("Đã tạo báo cáo môi trường mock.", "success")
        )
        actions.addWidget(install_button, 1)
        actions.addWidget(report_button, 1)
        card.add_layout(actions)
        return card

    def _build_tool_path_card(self) -> InfoCard:
        card = InfoCard("Đường dẫn công cụ")
        card.setMinimumWidth(430)

        fields = [
            ToolPathField(
                "afptool-rs",
                r"C:\Tools\afptool-rs\afptool-rs.exe",
                "(AFPT images)",
            ),
            ToolPathField(
                "lpunpack / lpmake",
                r"C:\Tools\lptools\lpunpack.exe",
                "(Logical partitions)",
            ),
            ToolPathField(
                "avbtool.py",
                r"C:\Tools\avbtool\avbtool.py",
                "(AVB)",
            ),
            ToolPathField(
                "Workspace root",
                r"D:\Workspaces\RockchipROM",
                "(thư mục làm việc)",
                browse_mode="directory",
            ),
        ]
        for field in fields:
            card.add_widget(field)

        card.add_widget(
            InfoCallout(
                "Gợi ý",
                "Các công cụ nên được đặt trong WSL (Ubuntu-24.04). Hệ thống sẽ ưu tiên đường dẫn trong WSL.",
            )
        )

        action_row = QHBoxLayout()
        action_row.addStretch(1)
        save_button = QPushButton("Lưu cấu hình")
        save_button.setObjectName("PrimaryButton")
        save_button.setCursor(Qt.CursorShape.PointingHandCursor)
        save_button.clicked.connect(
            lambda: self.log_panel.append_line(
                "Đã lưu cấu hình mock cho màn Setup.", "success"
            )
        )
        action_row.addWidget(save_button)
        card.add_layout(action_row)
        return card

    def _build_tool_row(
        self,
        name: str,
        status_text: str,
        status: str,
        icon_text: str,
        icon_color: str,
    ) -> QFrame:
        row = QFrame()
        row.setObjectName("ToolRow")
        row.setFixedHeight(39)
        row.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)

        layout = QHBoxLayout(row)
        layout.setContentsMargins(12, 4, 10, 4)
        layout.setSpacing(12)

        icon = QLabel(icon_text)
        icon.setObjectName("ToolIcon")
        icon.setAlignment(Qt.AlignmentFlag.AlignCenter)
        icon.setStyleSheet(
            f"""
            QLabel#ToolIcon {{
                background: {icon_color};
                color: white;
                border-radius: 6px;
                font-size: 9px;
                font-weight: 800;
            }}
            """
        )
        name_label = QLabel(name)
        name_label.setStyleSheet("font-weight: 600;")
        badge = StatusBadge(status_text, status)
        if status == "warn":
            badge.setMinimumWidth(112)
        chevron = QLabel("⌄")
        chevron.setStyleSheet(f"color: {COLORS['muted']}; font-size: 16px;")

        layout.addWidget(icon)
        layout.addWidget(name_label, 1)
        layout.addWidget(badge)
        layout.addWidget(chevron)
        return row

    def _scan_mock_environment(self) -> None:
        self.seed_logs()

    def _install_mock_dependencies(self) -> None:
        self.log_panel.append_line(
            "Mock: chuẩn bị cài dependency cơ bản qua WSL ở task backend sau.",
            "running",
        )
