import os
from pathlib import Path


def create_structure():
    # 项目根目录名
    root = Path("NextLink")

    # 定义需要创建的目录结构
    dirs = [
        "app",
        "sessions",
        "ui/workspace",
        "ui/session_views",
        "ui/components",
        "ui/styles",
        "core/serial",
        "core/camera",
        "core/protocol",
        "core/buffer",
        "api",
        "plugins/installed",
        "scripts/user_scripts",
        "common/utils",
        "data/logs",
        "data/sessions_exported",
        "data/captures",
        "resources/icons",
        "resources/themes",
        "resources/i18n",
        "build",
        "tests/unit",
        "tests/integration",
    ]

    # 定义需要初始化的文件及其基础内容
    files = {
        "main.py": "# Entry point\nimport sys\nfrom app.app import NextLinkApp\n\nif __name__ == '__main__':\n    app = NextLinkApp(sys.argv)\n    sys.exit(app.exec())",
        "pyproject.toml": "[project]\nname = 'NextLink'\nversion = '0.1.0'\ndependencies = ['PySide6', 'pyqtgraph', 'pyserial']",
        ".gitignore": "__pycache__/\n*.pyc\n/data/logs/*\n/data/captures/*\n.vscode/\n.idea/",

        # App 层
        "app/__init__.py": "",
        "app/app.py": "from PySide6.QtWidgets import QApplication\nfrom ui.main_window import MainWindow\n\nclass NextLinkApp(QApplication):\n    def __init__(self, args):\n        super().__init__(args)\n        self.window = MainWindow()\n        self.window.show()",
        "app/bootstrap.py": "def initialize_system():\n    # Initialize logging, paths, and core components\n    pass",
        "app/settings.py": "class Settings:\n    pass",

        # UI 层
        "ui/__init__.py": "",
        "ui/main_window.py": "from PySide6.QtWidgets import QMainWindow\n\nclass MainWindow(QMainWindow):\n    def __init__(self):\n        super().__init__()\n        self.setWindowTitle('NextLink')\n        self.resize(1100, 700)",

        # Common 层 (核心基础设施)
        "common/__init__.py": "",
        "common/bus.py": "class EventBus:\n    \"\"\"Global event bus for Pub/Sub\"\"\"\n    pass",
        "common/signals.py": "from PySide6.QtCore import QObject, Signal\n\nclass GlobalSignals(QObject):\n    # Example: data_received = Signal(bytes)\n    pass\n\nglobal_signals = GlobalSignals()",
        "common/logger.py": "import logging\ndef setup_logger():\n    pass",

        # Sessions 层
        "sessions/__init__.py": "",
        "sessions/base_session.py": "class BaseSession:\n    def __init__(self, session_id):\n        self.id = session_id\n    def start(self): pass\n    def stop(self): pass",
        "sessions/session_manager.py": "class SessionManager:\n    def __init__(self):\n        self.active_sessions = {}",

        # Core 层
        "core/__init__.py": "",
        "core/serial/serial_driver.py": "class SerialDriver:\n    pass",
        "core/buffer/ring_buffer.py": "class RingBuffer:\n    pass",

        # API 层
        "api/__init__.py": "",
        "api/ui_api.py": "class UI_API:\n    pass"
    }

    print(f"🚀 正在检查/构建项目结构: {root}")

    # 创建目录
    for d in dirs:
        dir_path = root / d
        # mkdir(exist_ok=True) 本身就是安全的，不会覆盖目录
        dir_path.mkdir(parents=True, exist_ok=True)

        # 自动在每个源码目录下补齐 __init__.py
        if not any(x in d for x in ["data", "resources", "build", "tests"]):
            init_file = dir_path / "__init__.py"
            # 使用 touch 的 exist_ok=True，如果文件存在则只更新时间戳，不改动内容
            init_file.touch(exist_ok=True)

    # 创建文件并写入内容 (增加安全检查)
    for file_path, content in files.items():
        full_path = root / file_path

        # ⭐ 核心改动：检查文件是否已经存在
        if not full_path.exists():
            with open(full_path, "w", encoding="utf-8") as f:
                f.write(content)
            print(f"  ✅ Created: {file_path}")
        else:
            # 如果文件已存在，跳过，保护现有代码
            print(f"  ⚠️  Skipped (File exists): {file_path}")

    print("\n🎉 项目结构同步完成！")
    print("现在你可以放心修改代码，再次运行脚本只会帮你补齐缺失的部分。")


if __name__ == "__main__":
    create_structure()