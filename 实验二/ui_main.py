# -*- coding: utf-8 -*-
"""
自动生成的UI代码，从 video_main.ui 转换而来
"""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                               QLabel, QProgressBar, QPushButton, QSpacerItem, QSizePolicy)
from PySide6.QtGui import QFont


class Ui_MainWindow:
    """生成的UI类"""
    
    def setupUi(self, MainWindow):
        """设置UI组件"""
        if MainWindow.objectName():
            MainWindow.setObjectName("MainWindow")
        
        # 设置窗口大小和位置
        MainWindow.setGeometry(0, 0, 800, 600)
        MainWindow.setWindowTitle("视频播放器 - 结合OpenCV和PySide6")
        MainWindow.setStyleSheet("QMainWindow {\n    background-color: #2b2b2b;\n}")
        
        # 创建中央widget
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.centralwidget.setStyleSheet("QWidget {\n    background-color: #2b2b2b;\n}")
        
        # 创建主垂直布局
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName("verticalLayout")
        self.verticalLayout.setSpacing(5)
        self.verticalLayout.setContentsMargins(5, 5, 5, 5)
        
        # 创建视频显示标签
        self.videoLabel = QLabel(self.centralwidget)
        self.videoLabel.setObjectName("videoLabel")
        self.videoLabel.setStyleSheet("QLabel {\n    background-color: black;\n    border: 2px solid #444;\n}")
        self.videoLabel.setText("等待视频加载...")
        self.videoLabel.setAlignment(Qt.AlignCenter)
        self.videoLabel.setMinimumSize(800, 450)
        self.verticalLayout.addWidget(self.videoLabel)
        
        # 创建进度条
        self.progressBar = QProgressBar(self.centralwidget)
        self.progressBar.setObjectName("progressBar")
        self.progressBar.setValue(0)
        self.progressBar.setStyleSheet(
            "QProgressBar {\n"
            "    border: 1px solid #444;\n"
            "    border-radius: 5px;\n"
            "    background-color: #444;\n"
            "    text-align: center;\n"
            "}\n"
            "QProgressBar::chunk {\n"
            "    background-color: #0d47a1;\n"
            "}"
        )
        self.verticalLayout.addWidget(self.progressBar)
        
        # 创建按钮布局
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName("horizontalLayout")
        
        # 播放按钮
        self.playButton = QPushButton(self.centralwidget)
        self.playButton.setObjectName("playButton")
        self.playButton.setText("播放")
        self.playButton.setStyleSheet(
            "QPushButton {\n"
            "    background-color: #0d47a1;\n"
            "    color: white;\n"
            "    border: none;\n"
            "    border-radius: 4px;\n"
            "    padding: 5px 15px;\n"
            "    font-size: 12px;\n"
            "}\n"
            "QPushButton:hover {\n"
            "    background-color: #1565c0;\n"
            "}\n"
            "QPushButton:pressed {\n"
            "    background-color: #0a3d91;\n"
            "}"
        )
        self.horizontalLayout.addWidget(self.playButton)
        
        # 停止按钮
        self.stopButton = QPushButton(self.centralwidget)
        self.stopButton.setObjectName("stopButton")
        self.stopButton.setText("停止")
        self.stopButton.setStyleSheet(
            "QPushButton {\n"
            "    background-color: #d32f2f;\n"
            "    color: white;\n"
            "    border: none;\n"
            "    border-radius: 4px;\n"
            "    padding: 5px 15px;\n"
            "    font-size: 12px;\n"
            "}\n"
            "QPushButton:hover {\n"
            "    background-color: #e53935;\n"
            "}\n"
            "QPushButton:pressed {\n"
            "    background-color: #b71c1c;\n"
            "}"
        )
        self.horizontalLayout.addWidget(self.stopButton)
        
        # 打开视频按钮
        self.openButton = QPushButton(self.centralwidget)
        self.openButton.setObjectName("openButton")
        self.openButton.setText("打开视频")
        self.openButton.setStyleSheet(
            "QPushButton {\n"
            "    background-color: #388e3c;\n"
            "    color: white;\n"
            "    border: none;\n"
            "    border-radius: 4px;\n"
            "    padding: 5px 15px;\n"
            "    font-size: 12px;\n"
            "}\n"
            "QPushButton:hover {\n"
            "    background-color: #43a047;\n"
            "}\n"
            "QPushButton:pressed {\n"
            "    background-color: #2e7d32;\n"
            "}"
        )
        self.horizontalLayout.addWidget(self.openButton)
        
        # 添加弹性空间
        spacerItem = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)
        self.horizontalLayout.addItem(spacerItem)
        
        self.verticalLayout.addLayout(self.horizontalLayout)
        
        # 设置中央widget
        MainWindow.setCentralWidget(self.centralwidget)
        
        # 创建菜单栏
        self.menubar = MainWindow.menuBar()
        self.menubar.setObjectName("menubar")
        self.menubar.setStyleSheet("QMenuBar {\n    background-color: #333;\n    color: white;\n}")
        
        # 创建状态栏
        self.statusbar = MainWindow.statusBar()
        self.statusbar.setObjectName("statusbar")
        self.statusbar.setStyleSheet("QStatusBar {\n    background-color: #333;\n    color: white;\n}")
        
        # 连接信号（如果需要）
        self.retranslateUi(MainWindow)
    
    def retranslateUi(self, MainWindow):
        """设置UI文本"""
        MainWindow.setWindowTitle("视频播放器 - 结合OpenCV和PySide6")
