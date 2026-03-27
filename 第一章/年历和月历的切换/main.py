import sys
import calendar
from PySide6.QtWidgets import QApplication, QMainWindow, QComboBox, QTextBrowser, QCalendarWidget
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile, Qt
from PySide6.QtGui import QFont, QTextCharFormat, QColor

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        loader = QUiLoader()
        ui_file = QFile("calendar_main.ui")
        ui_file.open(QFile.ReadOnly)
        self.ui = loader.load(ui_file)
        ui_file.close()
        self.setCentralWidget(self.ui)

        # 1. 查找控件
        self.calendar = self.ui.findChild(QCalendarWidget, "calendarWidget")
        self.yearCombo = self.ui.findChild(QComboBox, "yearCombo")
        self.textBrowser = self.ui.findChild(QTextBrowser, "textBrowser")

        # 2. 设置月历样式
        # self.calendar.setStyleSheet("""
        #     QCalendarWidget QWidget#qt_calendar_navigationbar {
        #         background-color: #206674;
        #     }
        #     QCalendarWidget QAbstractButton {
        #         color: white;
        #     }
        # """)
        
        # 周六周日设为红色
        fmt = QTextCharFormat()
        fmt.setForeground(QColor("red"))
        self.calendar.setWeekdayTextFormat(Qt.Saturday, fmt)
        self.calendar.setWeekdayTextFormat(Qt.Sunday, fmt)

        # 3. 初始化年历功能
        self.yearCombo.addItems([str(i) for i in range(2020, 2031)])
        self.yearCombo.setCurrentText("2026")
        # 使用等宽字体 (NSimSun)
        self.textBrowser.setFont(QFont("NSimSun", 10))
        self.textBrowser.setLineWrapMode(QTextBrowser.NoWrap) 
        self.yearCombo.currentTextChanged.connect(self.update_year_view)
        
        self.update_year_view("2026")

    def update_year_view(self, year_str):
        year = int(year_str)
        try:
            cal = calendar.LocaleTextCalendar(firstweekday=0, locale='zh_CN')
        except:
            cal = calendar.LocaleTextCalendar(firstweekday=0, locale='')
        
        # 获取原始年历文本
        # m=4 表示每行 4 个月份
        text = cal.formatyear(year, w=2, l=1, c=4, m=4)
        
        # 去掉“周”字：将“周一”替换为“一 ”，“周二”替换为“二 ”等
        # 注意：这里需要考虑空格对齐，汉字占2个半角字符位
        weekdays = ["一", "二", "三", "四", "五", "六", "日"]
        for day in weekdays:
            text = text.replace(f"周{day}", f" {day}")
            
        self.textBrowser.setPlainText(text)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())