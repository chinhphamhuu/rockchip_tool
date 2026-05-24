from __future__ import annotations

import argparse
import os
import sys

from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QApplication

from gui.main_window import MainWindow
from gui.theme import apply_theme


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Rockchip Android ROM Repack GUI",
    )
    parser.add_argument(
        "--smoke-test",
        action="store_true",
        help="Create the main window and exit without starting the event loop.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)

    app = QApplication(sys.argv[:1])
    app.setApplicationName("Rockchip Android ROM Repack GUI")
    app.setOrganizationName("Rockchip ROM GUI")
    apply_theme(app)

    window = MainWindow()

    if args.smoke_test:
        window.show()
        app.processEvents()
        print("SMOKE TEST PASS")
        return 0

    auto_exit_ms = os.environ.get("ROCKCHIP_GUI_AUTO_EXIT_MS")
    if auto_exit_ms:
        QTimer.singleShot(int(auto_exit_ms), app.quit)

    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
