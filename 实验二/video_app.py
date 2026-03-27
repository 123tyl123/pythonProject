# -*- coding: utf-8 -*-
"""
视频播放器 - 结合OpenCV和PySide6
支持打开视频文件并实现播放、停止功能
"""

import sys
import cv2
from pathlib import Path
from PySide6.QtWidgets import QApplication, QMainWindow, QFileDialog
from PySide6.QtGui import QPixmap, QImage
from PySide6.QtCore import Qt, QTimer

from ui_main import Ui_MainWindow


class VideoApp(QMainWindow):
    def __init__(self):
        super().__init__()
        
        # 从UI定义设置界面
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        
        # 视频相关属性
        self.file_path = None
        self.cap = None
        self.frame_count = 0
        self.count = 0  # 当前帧数
        self.is_playing = False
        
        # 定时器，用于控制视频播放
        self.timer = QTimer()
        self.timer.timeout.connect(self.play_video)
        self.timer.setInterval(30)  # 30ms更新一帧
        
        # 连接按钮信号
        self.ui.openButton.clicked.connect(self.open_video)
        self.ui.playButton.clicked.connect(self.start_playing)
        self.ui.stopButton.clicked.connect(self.stop_video)
        
        # 初始状态
        self.ui.statusbar.showMessage("就绪")
        
        # 尝试加载默认视频
        self.load_default_video()
    
    def load_default_video(self):
        """尝试加载默认视频"""
        # 方式1：使用脚本所在目录的相对路径
        script_dir = Path(__file__).parent
        default_video = script_dir / "视频播放" / "animal.mp4"
        
        # 方式2：如果方式1失败，尝试从项目根目录
        if not default_video.exists():
            root_dir = Path(__file__).parent.parent
            default_video = root_dir / "实验二" / "视频播放" / "animal.mp4"
        
        # 方式3：如果仍然失败，尝试当前工作目录
        if not default_video.exists():
            default_video = Path.cwd() / "实验二" / "视频播放" / "animal.mp4"
        
        if default_video.exists():
            self.load_video_file(str(default_video))
        else:
            self.ui.statusbar.showMessage(f"未找到默认视频，请手动打开。尝试路径：{default_video}")

    
    def open_video(self):
        """打开视频文件"""
        file_filter = "视频文件 (*.mp4 *.avi *.mov *.flv);;所有文件 (*.*)"
        file_path, _ = QFileDialog.getOpenFileName(self, "打开视频", "", file_filter)
        
        if file_path:
            self.load_video_file(file_path)
    
    def load_video_file(self, file_path):
        """加载视频文件的通用方法"""
        self.file_path = file_path
        
        # 关闭之前的视频
        if self.cap is not None:
            self.cap.release()
        
        # 启动视频文件
        self.cap = cv2.VideoCapture(self.file_path)
        
        # 在状态栏中说明视频状态
        self.ui.statusbar.showMessage(f"正在启动视频：{Path(self.file_path).name}")
        
        # 设置进度条为 0
        self.ui.progressBar.setValue(0)
        
        if self.cap.isOpened():
            # 获取视频总帧数
            self.frame_count = int(self.cap.get(cv2.CAP_PROP_FRAME_COUNT))
            self.count = 0
            
            # 显示第一帧
            ret, frame = self.cap.read()
            if ret:
                self.display_frame(frame)
                self.ui.statusbar.showMessage(f"已加载: {Path(self.file_path).name} (总帧数: {self.frame_count})")
        else:
            self.ui.statusbar.showMessage("无法打开视频文件")
            self.file_path = None
    
    def start_playing(self):
        """开始播放视频"""
        if self.file_path is None:
            self.ui.statusbar.showMessage("请先打开视频文件")
            return
        
        if not self.is_playing:
            self.is_playing = True
            self.timer.start()
            self.ui.statusbar.showMessage(f"正在播放视频: {Path(self.file_path).name}")
            self.ui.playButton.setText("暂停")
        else:
            # 暂停
            self.is_playing = False
            self.timer.stop()
            self.ui.statusbar.showMessage("已暂停")
            self.ui.playButton.setText("播放")
    
    def play_video(self):
        """逐帧播放视频"""
        if self.cap is None or not self.cap.isOpened():
            self.stop_video()
            return
        
        # 读取一帧
        ret, frame = self.cap.read()
        
        if ret:
            self.count += 1
            
            # 将 opencv 读取的图像的颜色从 BGR 调整为 RGB
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            
            # 设置进度条的百分比
            self.ui.progressBar.setValue(int(100 * self.count / self.frame_count))
            
            # 获取每帧视频的尺寸和通道数
            height, width, channel = frame.shape
            
            # 将当前的视频帧写入到图片中
            image = QImage(frame.data, width, height, channel * width, QImage.Format_RGB888)
            
            # 将生成的图片写入到标签的画布中
            self.ui.videoLabel.setPixmap(QPixmap.fromImage(image))
            
            # 设置状态栏
            self.ui.statusbar.showMessage(f"正在播放视频{Path(self.file_path).name} ({self.count}/{self.frame_count})")
        
        elif self.count == self.frame_count:
            # 如果已经播放到尾部
            self.timer.stop()
            self.cap.release()
            self.ui.statusbar.showMessage("停止播放视频")
            self.ui.playButton.setText("播放")
            self.is_playing = False
    
    def stop_video(self):
        """停止播放视频"""
        self.timer.stop()
        
        if self.cap is not None:
            self.cap.release()
            self.ui.statusbar.showMessage("停止播放视频")
        
        self.is_playing = False
        self.count = 0
        self.ui.progressBar.setValue(0)
        self.ui.videoLabel.setText("等待视频加载...")
        self.ui.playButton.setText("播放")
    
    def display_frame(self, frame):
        """显示单帧图像"""
        # 将OpenCV读取的图像颜色从BGR调整为RGB
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
        # 获取尺寸和通道数
        height, width, channel = frame.shape
        
        # 创建QImage
        image = QImage(frame.data, width, height, channel * width, QImage.Format_RGB888)
        
        # 显示图像
        self.ui.videoLabel.setPixmap(QPixmap.fromImage(image))


def main():
    app = QApplication(sys.argv)
    window = VideoApp()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
