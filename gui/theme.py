from __future__ import annotations

from PySide6.QtWidgets import QApplication


COLORS = {
    "background": "#F5F7FB",
    "surface": "#FFFFFF",
    "surface_subtle": "#F8FAFC",
    "border": "#DDE3EA",
    "border_soft": "#E8EDF3",
    "text": "#111827",
    "muted": "#5E6673",
    "muted_light": "#8A94A6",
    "primary": "#0B6FEF",
    "primary_dark": "#075DCB",
    "primary_soft": "#EAF3FF",
    "ok": "#168A2E",
    "ok_soft": "#DFF4E2",
    "warning": "#C66A00",
    "warning_soft": "#FFF1DC",
    "error": "#D92D20",
    "error_soft": "#FFE4E2",
    "idle": "#6B7280",
    "idle_soft": "#EEF1F5",
}


def apply_theme(app: QApplication) -> None:
    app.setStyle("Fusion")
    app.setStyleSheet(
        f"""
        QWidget {{
            color: {COLORS["text"]};
            font-family: "Segoe UI", "Arial";
            font-size: 14px;
        }}

        QMainWindow, QWidget#AppRoot {{
            background: {COLORS["background"]};
        }}

        QWidget#Sidebar {{
            background: {COLORS["surface"]};
            border-right: 1px solid {COLORS["border"]};
        }}

        QPushButton#SidebarButton {{
            border: 0;
            border-radius: 8px;
            color: {COLORS["text"]};
            font-size: 16px;
            font-weight: 500;
            padding: 0 16px;
            text-align: left;
            background: transparent;
        }}

        QPushButton#SidebarButton:hover {{
            background: {COLORS["surface_subtle"]};
        }}

        QPushButton#SidebarButton:checked {{
            color: {COLORS["primary"]};
            background: {COLORS["primary_soft"]};
            font-weight: 650;
            border-left: 4px solid {COLORS["primary"]};
            padding-left: 12px;
        }}

        QLabel#AppVersion {{
            color: {COLORS["muted"]};
        }}

        QLabel#PageTitle {{
            font-size: 28px;
            font-weight: 750;
            color: {COLORS["text"]};
        }}

        QLabel#PageSubtitle {{
            font-size: 15px;
            color: {COLORS["muted"]};
        }}

        QFrame#Card {{
            background: {COLORS["surface"]};
            border: 1px solid {COLORS["border"]};
            border-radius: 8px;
        }}

        QLabel#CardTitle {{
            font-size: 17px;
            font-weight: 700;
        }}

        QLabel#SectionLabel {{
            color: {COLORS["text"]};
            font-weight: 650;
        }}

        QLabel#MutedText {{
            color: {COLORS["muted"]};
        }}

        QLabel#HelpDot {{
            border: 1px solid {COLORS["muted_light"]};
            border-radius: 8px;
            color: {COLORS["muted"]};
            min-width: 16px;
            max-width: 16px;
            min-height: 16px;
            max-height: 16px;
            font-size: 11px;
        }}

        QLabel#ToolIcon {{
            border-radius: 6px;
            color: white;
            font-size: 10px;
            font-weight: 750;
            min-width: 24px;
            max-width: 24px;
            min-height: 24px;
            max-height: 24px;
        }}

        QFrame#ToolRow {{
            background: {COLORS["surface"]};
            border-bottom: 1px solid {COLORS["border_soft"]};
        }}

        QLineEdit {{
            background: {COLORS["surface_subtle"]};
            border: 1px solid {COLORS["border"]};
            border-radius: 6px;
            padding: 8px 10px;
            selection-background-color: {COLORS["primary"]};
        }}

        QLineEdit:focus {{
            border: 1px solid {COLORS["primary"]};
            background: {COLORS["surface"]};
        }}

        QPushButton {{
            border: 1px solid {COLORS["border"]};
            border-radius: 6px;
            background: {COLORS["surface"]};
            padding: 8px 14px;
            min-height: 22px;
            font-weight: 550;
        }}

        QPushButton:hover {{
            border-color: #B9C4D2;
            background: {COLORS["surface_subtle"]};
        }}

        QPushButton:disabled {{
            color: {COLORS["muted_light"]};
            background: #F1F3F7;
        }}

        QPushButton#PrimaryButton {{
            color: white;
            border: 1px solid {COLORS["primary"]};
            background: {COLORS["primary"]};
        }}

        QPushButton#PrimaryButton:hover {{
            background: {COLORS["primary_dark"]};
        }}

        QPushButton#ToolButton {{
            min-width: 34px;
            max-width: 34px;
            min-height: 34px;
            max-height: 34px;
            padding: 0;
            border-radius: 17px;
            color: {COLORS["muted"]};
        }}

        QFrame#InfoCallout {{
            background: {COLORS["primary_soft"]};
            border: 1px solid #A7CCFF;
            border-radius: 8px;
        }}

        QFrame#LogPanel {{
            background: {COLORS["surface"]};
            border: 1px solid {COLORS["border"]};
            border-radius: 8px;
        }}

        QTextEdit#LogText, QTextEdit#CommandPreview {{
            background: {COLORS["surface"]};
            border: 0;
            font-family: "Consolas", "Cascadia Mono", monospace;
            font-size: 12px;
            selection-background-color: {COLORS["primary_soft"]};
        }}

        QTableWidget {{
            background: {COLORS["surface"]};
            border: 1px solid {COLORS["border_soft"]};
            border-radius: 6px;
            gridline-color: {COLORS["border_soft"]};
        }}

        QHeaderView::section {{
            background: {COLORS["surface_subtle"]};
            border: 0;
            border-bottom: 1px solid {COLORS["border"]};
            padding: 7px;
            font-weight: 650;
        }}
        """
    )
