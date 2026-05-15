# ui/styles/theme.py
class DarkTheme:
    MAIN_BG = "#2b2b2b"
    TITLE_BG = "#3c3f41"
    SIDE_BG = "#3c3f41"
    ACCENT_COLOR = "#3574ad"  # 经典科技蓝
    TEXT_MAIN = "#afafaf"
    BORDER_COLOR = "#2b2b2b"

    QSS = f"""
    #MainFrame {{
        background-color: {MAIN_BG};
        border: 1px solid {BORDER_COLOR};
        border-radius: 12px;
    }}
    #TitleBar {{
        background-color: {TITLE_BG};
        border-top-left-radius: 12px;
        border-top-right-radius: 12px;
    }}
    #SidePanel {{
        background-color: {SIDE_BG};
        border: none;
    }}
    QTabWidget::pane {{ border: none; background: {MAIN_BG}; }}
    QTabBar::tab {{
        background: {TITLE_BG};
        color: {TEXT_MAIN};
        padding: 8px 20px;
        border-top-left-radius: 4px;
        border-top-right-radius: 4px;
    }}
    QTabBar::tab:selected {{
        background: {MAIN_BG};
        border-bottom: 2px solid {ACCENT_COLOR};
    }}
    """