# ui/components/side_panel.py
from PySide6.QtWidgets import QFrame, QVBoxLayout, QLabel
from PySide6.QtCore import QPropertyAnimation, QEasingCurve, QSize


class AnimatedPanel(QFrame):
    def __init__(self, title, parent=None):
        super().__init__(parent)
        self.setObjectName("SidePanel")
        self.setFixedWidth(0)  # 初始隐藏

        layout = QVBoxLayout(self)
        self.title_label = QLabel(title)
        self.title_label.setStyleSheet("font-weight: bold; color: #fff;")
        layout.addWidget(self.title_label)
        layout.addStretch()

    def toggle(self, expand: bool):
        target_width = 250 if expand else 0
        self.ani = QPropertyAnimation(self, b"minimumWidth")
        self.ani.setDuration(300)
        self.ani.setStartValue(self.width())
        self.ani.setEndValue(target_width)
        self.ani.setEasingCurve(QEasingCurve.InOutQuad)

        self.ani_max = QPropertyAnimation(self, b"maximumWidth")
        self.ani_max.setDuration(300)
        self.ani_max.setStartValue(self.width())
        self.ani_max.setEndValue(target_width)
        self.ani_max.setEasingCurve(QEasingCurve.InOutQuad)

        self.ani.start()
        self.ani_max.start()