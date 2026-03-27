
import sys
from PySide6.QtWidgets import QMainWindow, QLabel, QVBoxLayout, QWidget
from PySide6.QtGui import QPixmap, QPainter, QPen, QColor
from PySide6.QtCore import Qt


class OlympicRingsWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("奥运五环")
        self.setGeometry(100, 100, 600, 400)
        
        # 创建中央widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # 创建垂直布局
        layout = QVBoxLayout(central_widget)
           
        
        # 创建五环图像并显示
        pixmap = self.draw_olympic_rings(500, 250)
        
        # 创建图像标签
        image_label = QLabel()
        image_label.setPixmap(pixmap)
        image_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(image_label)
        
        central_widget.setLayout(layout)
    
    def draw_olympic_rings(self, width, height):
        """绘制奥运五环"""
        pixmap = QPixmap(width, height)
        pixmap.fill(Qt.white)
        
        painter = QPainter(pixmap)
        painter.setRenderHint(QPainter.Antialiasing, True)
        
        # 设置笔的参数
        pen = QPen()
        pen.setWidth(8)
        pen.setCapStyle(Qt.RoundCap)
        pen.setJoinStyle(Qt.RoundJoin)
        
        # 五环的位置和颜色定义
        radius = 50
        y1 = height // 3
        y2 = int(height // 3 + radius * 1.3)
        
        # 五环信息列表：(x_ratio, y, color)
        rings = [
            (1/6, y1, QColor(0, 85, 204)),      # 蓝色环
            (1/2, y1, QColor(0, 0, 0)),          # 黑色环
            (5/6, y1, QColor(239, 65, 53)),      # 红色环
            (1/3, y2, QColor(255, 204, 0)),      # 黄色环
            (2/3, y2, QColor(0, 153, 87)),       # 绿色环
        ]
        
        # 循环绘制五环
        for x_ratio, y, color in rings:
            pen.setColor(color)
            painter.setPen(pen)
            x = int(width * x_ratio - radius)
            y_pos = int(y - radius)
            painter.drawEllipse(x, y_pos, int(radius * 2), int(radius * 2))
        
        painter.end()
        return pixmap


if __name__ == "__main__":
    app_instance = None
    
    def main():
        global app_instance
        from PySide6.QtWidgets import QApplication
        
        app_instance = QApplication(sys.argv)
        window = OlympicRingsWindow()
        window.show()
        sys.exit(app_instance.exec())
    
    main()
