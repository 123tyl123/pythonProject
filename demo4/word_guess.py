import sys
import random
import pyttsx3
from PySide6.QtWidgets import QApplication, QMainWindow
from ui_word_guess import Ui_MainWindow

class WordGuessApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        
        # 初始化游戏数据
        self.words = {
            'easy': ['cat', 'dog', 'sun', 'moon', 'star', 'tree', 'book', 'pen', 'car', 'bike'],
            'medium': ['apple', 'banana', 'computer', 'keyboard', 'mouse', 'pencil', 'school', 'teacher', 'student', 'friend'],
            'hard': ['programming', 'algorithm', 'database', 'interface', 'application', 'development', 'technology', 'engineering', 'architecture', 'infrastructure']
        }
        self.current_word = ""
        self.shuffled_word = ""
        self.score = 0
        self.total_attempts = 0
        self.difficulty = 'easy'
        
        # 绑定信号与槽
        self.ui.input_line.returnPressed.connect(self.check_answer)
        self.ui.start_button.clicked.connect(self.start_game)
        self.ui.hint_button.clicked.connect(self.show_hint)
        self.ui.difficulty_combo.currentTextChanged.connect(self.change_difficulty)
        
        # 设置初始状态
        self.update_status()
    
    def change_difficulty(self, text):
        """更改游戏难度"""
        self.difficulty = text
    
    def start_game(self):
        """开始游戏，随机选择单词并打乱顺序"""
        # 从当前难度的单词列表中随机选择一个单词
        self.current_word = random.choice(self.words[self.difficulty])
        # 打乱单词顺序
        self.shuffled_word = ''.join(random.sample(self.current_word, len(self.current_word)))
        # 显示打乱后的单词
        self.ui.word_label.setText(self.shuffled_word)
        # 清空输入框
        self.ui.input_line.clear()
        # 启用提示按钮
        self.ui.hint_button.setEnabled(True)
        # 更新状态栏
        self.update_status()
    
    def show_hint(self):
        """语音播放当前单词作为提示"""
        if self.current_word:
            self.ui.statusbar.showMessage(f"正在播放单词语音...", 2000)
            try:
                # 重新初始化引擎，确保每次状态都是干净的，解决“只能播放一次”的问题
                engine = pyttsx3.init()
                # 从滑块获取当前音量 (0-100 转换为 0.0-1.0)
                engine.setProperty('volume', self.ui.volume_slider.value() / 100.0)
                engine.say(self.current_word)
                engine.runAndWait()
                engine.stop()
            except Exception as e:
                self.ui.statusbar.showMessage(f"语音播放出错: {str(e)}", 3000)
    
    def check_answer(self):
        """检查用户输入的答案是否正确"""
        user_answer = self.ui.input_line.text().lower()
        if user_answer == self.current_word:
            self.score += 1
            self.total_attempts += 1
            self.ui.statusbar.showMessage("恭喜，回答正确！", 3000)
            # 自动开始下一轮
            self.start_game()
        else:
            self.total_attempts += 1
            self.ui.statusbar.showMessage("回答错误，请再试一次！", 3000)
        # 更新状态栏
        self.update_status()
    
    def update_status(self):
        """更新状态栏显示"""
        if self.total_attempts > 0:
            accuracy = (self.score / self.total_attempts) * 100
            status_text = f"答题进度: {self.total_attempts} 题, 正确率: {accuracy:.1f}%"
        else:
            status_text = "答题进度: 0 题, 正确率: 0.0%"
        self.ui.statusbar.showMessage(status_text)

if __name__ == "__main__":
    print("猜单词应用程序启动中...")
    app = QApplication(sys.argv)
    window = WordGuessApp()
    window.show()
    print("应用程序已启动，窗口已显示")
    sys.exit(app.exec())
