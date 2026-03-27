from PySide6.QtWidgets import QApplication, QMainWindow, QFileDialog
from PySide6.QtGui import QPixmap, QImage, QPainter, QFont
from PySide6.QtCore import Qt
import sys
import cv2
from ui_main import Ui_MainWindow

class VideoApp02(QMainWindow):
    def __init__(self):
        super(VideoApp02, self).__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.progressBar.setValue(0)
        self.file_path = None
        self.count = 0
        self.frame_count = 0
        
        # 绑定按钮点击事件
        self.ui.btnOpen.clicked.connect(self.openVideo)

    def openVideo(self):
        # 使用 QFileDialog 获取视频文件路径
        file_name, _ = QFileDialog.getOpenFileName(self, "选择视频文件", r"d:\develop\pyCharm\PythonProject\demo3\视频播放", "Video Files (*.mp4 *.avi *.mkv)")
        if file_name:
            self.file_path = file_name
            self.playVideo()

    def playVideo(self):
        # 启动视频文件
        self.cap = cv2.VideoCapture(self.file_path)
        # 在状态栏中说明视频状态
        self.ui.statusbar.showMessage(f"正在启动视频: {self.file_path}")
        # 设置进度条为 0
        self.ui.progressBar.setValue(0)
        # 获得视频总帧数
        self.frame_count = self.cap.get(cv2.CAP_PROP_FRAME_COUNT)
        self.count = 0
        
        while self.cap.isOpened():
            ret, frame = self.cap.read()
            if ret:
                self.count += 1
                # 将 opencv 读取的图像颜色从 BGR 调整为 RGB
                frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                # 设置进度条的百分比
                self.ui.progressBar.setValue(int(100 * self.count // self.frame_count))
                
                # 获取每帧视频的尺寸和通道
                height, width, channel = frame.shape
                # 将当前的视频帧写入到图片中
                image = QImage(frame.data, width, height, channel * width, QImage.Format_RGB888)
                # 将生成的图片写入到标签的画布中
                self.ui.videoLabel.setPixmap(QPixmap.fromImage(image))
                
                # 设置状态栏
                self.ui.statusbar.showMessage(f"正在播放视频: {self.file_path}")
                
                # 为了防止界面卡死，需要手动刷新事件循环
                QApplication.processEvents()
                
                # 控制播放速度 (opencv 默认帧率通常需要一定的延时)
                # cv2.waitKey(int(1000/self.cap.get(cv2.CAP_PROP_FPS))) # 这个在 GUI 中可能不是很好用，这里用 QThread 或 QTimer 更好，但为了模仿原图 logic：
                # 如果不加延时，视频会播放得非常快
                if cv2.waitKey(1) & 0xFF == ord('q'):
                    break
            elif self.count == self.frame_count:
                # 如果已经播放到尾部
                self.ui.statusbar.showMessage("播放结束")
                break
            else:
                break
        
        self.cap.release()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = VideoApp02()
    window.show()
    sys.exit(app.exec())
