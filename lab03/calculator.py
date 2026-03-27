"""
简易计算器 - 使用 Qt Designer 设计的界面
步骤1：使用 Qt Designer 设计 calculator.ui
步骤2：本程序加载 UI 并实现计算逻辑
"""
import sys
from pathlib import Path

from PySide6.QtWidgets import QApplication, QMessageBox
from PySide6.QtCore import Slot
from PySide6.QtUiTools import loadUiType

# 加载 UI 文件，返回表单类和基类
ui_file = Path(__file__).parent / "calculator.ui"
form_type, base_type = loadUiType(str(ui_file))


class CalculatorApp(base_type, form_type):
    """简易计算器应用，继承自 UI 文件定义的界面"""

    def __init__(self):
        super().__init__()
        self.setupUi(self)

    @Slot()
    def count(self):
        """执行计算并显示结果"""
        try:
            num1_str = self.firstLineEdit.text().strip()
            num2_str = self.secondLineEdit.text().strip()
            operator = self.comboBox.currentText()

            if not num1_str or not num2_str:
                self.resultLineEdit.setText("请输入数字")
                return

            num1 = float(num1_str)
            num2 = float(num2_str)

            if operator == "+":
                result = num1 + num2
            elif operator == "-":
                result = num1 - num2
            elif operator == "*":
                result = num1 * num2
            elif operator == "/":
                if num2 == 0:
                    self.resultLineEdit.setText("除数不能为0")
                    return
                result = num1 / num2
            else:
                self.resultLineEdit.setText("未知运算符")
                return

            self.resultLineEdit.setText(str(result))
        except ValueError:
            self.resultLineEdit.setText("格式错误")
        except Exception as e:
            self.resultLineEdit.setText(f"错误: {e}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = CalculatorApp()
    window.show()
    sys.exit(app.exec())
