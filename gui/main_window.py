from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QHBoxLayout, QMainWindow, QStackedWidget, QVBoxLayout, QWidget

from gui.placeholders import PlaceholderTab
from gui.setup_tab import SetupTab
from gui.sidebar import Sidebar
from gui.widgets import LogPanel


class MainWindow(QMainWindow):
    TAB_LABELS = [
        "Setup",
        "Project",
        "Unpack",
        "Analyze",
        "Edit ROM Folder",
        "Apply Changes",
        "Rebuild Super",
        "Repack",
        "Verify",
    ]

    PLACEHOLDER_COPY = {
        "Project": ("Tạo project", "Chọn ROM gốc và workspace để bắt đầu tạo project mới."),
        "Unpack": ("Giải nén ROM", "Trích xuất các thành phần từ ROM Rockchip để phục vụ chỉnh sửa và repack."),
        "Analyze": ("Phân tích ROM", "Phân tích cấu trúc và thông tin chi tiết của ROM đã unpack."),
        "Edit ROM Folder": (
            "Thư mục ROM có thể chỉnh sửa",
            "Thư mục dưới đây là vùng làm việc tạm. Mọi thay đổi sẽ được quét và áp dụng ở bước sau.",
        ),
        "Apply Changes": (
            "Áp dụng thay đổi và tự động resize",
            "Xem trước thay đổi, áp dụng diff, tự động sửa quyền và resize ảnh hệ thống.",
        ),
        "Rebuild Super": (
            "Rebuild super.img",
            "Phân tích lpdump và tạo lại super.img với lpmake.",
        ),
        "Repack": (
            "Đóng gói lại ROM",
            "Đóng gói các thành phần và tạo ROM final sẵn sàng để verify offline.",
        ),
        "Verify": (
            "Kiểm tra ROM final",
            "Kiểm tra và xác minh ROM sau khi rebuild, chỉ theo luồng verify offline.",
        ),
    }

    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Rockchip Android ROM Repack GUI")
        self.setWindowIcon(QIcon())
        self.resize(1420, 980)
        self.setMinimumSize(1180, 760)

        root = QWidget()
        root.setObjectName("AppRoot")
        self.setCentralWidget(root)

        layout = QHBoxLayout(root)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        self.sidebar = Sidebar(self.TAB_LABELS)
        layout.addWidget(self.sidebar)

        content_shell = QWidget()
        content_layout = QVBoxLayout(content_shell)
        content_layout.setContentsMargins(0, 0, 0, 0)
        content_layout.setSpacing(0)

        self.log_panel = LogPanel()
        self.stack = QStackedWidget()
        self.stack.setContentsMargins(0, 0, 0, 0)

        self.setup_tab = SetupTab(self.log_panel)
        self.stack.addWidget(self.setup_tab)

        for label in self.TAB_LABELS[1:]:
            title, subtitle = self.PLACEHOLDER_COPY[label]
            self.stack.addWidget(PlaceholderTab(title, subtitle))

        content_layout.addWidget(self.stack, 1)

        log_container = QWidget()
        log_layout = QVBoxLayout(log_container)
        log_layout.setContentsMargins(34, 0, 34, 18)
        log_layout.setSpacing(0)
        log_layout.addWidget(self.log_panel)
        content_layout.addWidget(log_container, 0)

        layout.addWidget(content_shell, 1)

        self.sidebar.current_changed.connect(self._change_tab)
        self.sidebar.select(0)
        self.setup_tab.seed_logs()

    def _change_tab(self, index: int) -> None:
        self.stack.setCurrentIndex(index)
        label = self.TAB_LABELS[index]
        if label == "Setup":
            self.setup_tab.seed_logs()
        else:
            self.log_panel.seed(
                [
                    (
                        "10:00:00",
                        "info",
                        f"Tab {label} đang chờ task triển khai. Chưa chạy lệnh WSL.",
                    )
                ]
            )
