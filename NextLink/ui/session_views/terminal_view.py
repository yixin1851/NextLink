# ui/session_views/terminal_view.py
from PySide6.QtWidgets import QWidget, QVBoxLayout, QTextEdit, QLineEdit


class TerminalView(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        layout = QVBoxLayout(self)

        self.display = QTextEdit()
        self.display.setReadOnly(True)
        self.display.setStyleSheet("background: #1e1e1e; color: #dcdcdc; border: none;")

        self.input = QLineEdit()
        self.input.setPlaceholderText("输入命令...")
        self.input.setStyleSheet("background: #2b2b2b; color: white; border: 1px solid #3c3f41;")

        layout.addWidget(self.display, stretch=3)
        layout.addWidget(self.input, stretch=1)