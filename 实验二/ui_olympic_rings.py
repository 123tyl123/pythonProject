# -*- coding: utf-8 -*-
"""
自动生成的UI代码，从 olympic_rings.ui 转换而来
"""

from PySide6.QtCore import Qt, QSize
from PySide6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QLabel)
from PySide6.QtGui import QFont


class Ui_OlympicRingsWindow:
    """生成的UI类"""
    
    def setupUi(self, OlympicRingsWindow):
        """设置UI组件"""
        if OlympicRingsWindow.objectName():
            OlympicRingsWindow.setObjectName("OlympicRingsWindow")
        
        # 设置窗口大小和位置
        OlympicRingsWindow.setGeometry(100, 100, 600, 400)
        OlympicRingsWindow.setWindowTitle("奥运五环")
        OlympicRingsWindow.setStyleSheet("QMainWindow {\n    background-color: #f0f0f0;\n}")
        
        # 创建中央widget
        self.centralwidget = QWidget(OlympicRingsWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.centralwidget.setStyleSheet("QWidget {\n    background-color: white;\n}")
        
        # 创建垂直布局
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName("verticalLayout")
        self.verticalLayout.setSpacing(10)
        self.verticalLayout.setContentsMargins(5, 5, 5, 5)
        
        # 创建标题标签
        self.titleLabel = QLabel(self.centralwidget)
        self.titleLabel.setObjectName("titleLabel")
        self.titleLabel.setText("结合PySide6库绘制：奥运五环。")
        self.titleLabel.setAlignment(Qt.AlignCenter)
        
        # 设置标题样式
        title_font = QFont()
        title_font.setPointSize(14)
        title_font.setBold(True)
        self.titleLabel.setFont(title_font)
        self.titleLabel.setStyleSheet(
            "QLabel {\n"
            "    font-size: 14px;\n"
            "    font-weight: bold;\n"
            "    color: #333333;\n"
            "    padding: 10px;\n"
            "}"
        )
        self.verticalLayout.addWidget(self.titleLabel)
        
        # 创建图像标签
        self.imageLabel = QLabel(self.centralwidget)
        self.imageLabel.setObjectName("imageLabel")
        self.imageLabel.setText("")
        self.imageLabel.setAlignment(Qt.AlignCenter)
        self.imageLabel.setScaledContents(True)
        self.imageLabel.setMinimumSize(QSize(500, 250))
        self.verticalLayout.addWidget(self.imageLabel)
        
        # 设置中央widget
        OlympicRingsWindow.setCentralWidget(self.centralwidget)
        
        # 创建菜单栏
        self.menubar = OlympicRingsWindow.menuBar()
        self.menubar.setObjectName("menubar")
        
        # 创建状态栏
        self.statusbar = OlympicRingsWindow.statusBar()
        self.statusbar.setObjectName("statusbar")
        
        # 连接功能（如果需要）
        self.retranslateUi(OlympicRingsWindow)
    
    def retranslateUi(self, OlympicRingsWindow):
        """设置UI文本"""
        OlympicRingsWindow.setWindowTitle("奥运五环")
