"""
简易日历 - 使用 Qt Designer 设计的界面
步骤1：使用 Qt Designer 设计 calendar.ui
步骤2：本程序加载 UI 并实现时间更新逻辑
"""
import sys
from pathlib import Path

from PySide6.QtWidgets import QApplication
from PySide6.QtCore import QTimer, QDateTime, Qt
from PySide6.QtUiTools import loadUiType

# 加载 UI 文件
ui_file = Path(__file__).parent / "calendar.ui"
form_type, base_type = loadUiType(str(ui_file))


class CalendarApp(base_type, form_type):
    """简易日历应用，继承自 UI 文件定义的界面"""

    def __init__(self):
        super().__init__()
        self.setupUi(self)

        # 设置定时器，每秒更新一次时间
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_time)
        self.timer.start(1000)  # 1000 毫秒 = 1 秒

        # 初始化时先显示一次时间
        self.update_time()

    def update_time(self):
        """更新并显示当前时间"""
        current_time = QDateTime.currentDateTime().toString("yyyy-MM-dd hh:mm:ss")
        self.timeLabel.setText(f"当前时间: {current_time}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = CalendarApp()
    window.show()
    sys.exit(app.exec())
