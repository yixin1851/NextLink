# ui/workspace/tab_workspace.py
from PySide6.QtWidgets import QTabWidget, QWidget, QVBoxLayout, QLabel

class TabWorkspace(QTabWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setTabsClosable(True)
        self.setMovable(True)
        self.tabCloseRequested.connect(self.close_session)

    def add_session(self, name, view_widget):
        index = self.addTab(view_widget, name)
        self.setCurrentIndex(index)

    def close_session(self, index):
        if self.count() > 1:
            self.removeTab(index)