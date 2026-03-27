from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QHBoxLayout, QLabel,
    QLineEdit, QMainWindow, QPushButton, QSizePolicy,
    QSlider, QStatusBar, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(800, 500)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.main_layout = QHBoxLayout(self.centralwidget)
        self.main_layout.setObjectName(u"main_layout")
        self.left_widget = QWidget(self.centralwidget)
        self.left_widget.setObjectName(u"left_widget")
        self.left_layout = QVBoxLayout(self.left_widget)
        self.left_layout.setObjectName(u"left_layout")
        self.word_label = QLabel(self.left_widget)
        self.word_label.setObjectName(u"word_label")
        font = QFont()
        font.setPointSize(36)
        font.setBold(True)
        self.word_label.setFont(font)
        self.word_label.setStyleSheet(u"margin: 20px;")
        self.word_label.setAlignment(Qt.AlignCenter)

        self.left_layout.addWidget(self.word_label)

        self.input_layout = QHBoxLayout()
        self.input_layout.setObjectName(u"input_layout")
        self.input_label = QLabel(self.left_widget)
        self.input_label.setObjectName(u"input_label")
        self.input_label.setStyleSheet(u"font-size: 16px;")

        self.input_layout.addWidget(self.input_label)

        self.input_line = QLineEdit(self.left_widget)
        self.input_line.setObjectName(u"input_line")

        self.input_layout.addWidget(self.input_line)


        self.left_layout.addLayout(self.input_layout)

        self.button_layout = QHBoxLayout()
        self.button_layout.setObjectName(u"button_layout")
        self.start_button = QPushButton(self.left_widget)
        self.start_button.setObjectName(u"start_button")

        self.button_layout.addWidget(self.start_button)

        self.hint_button = QPushButton(self.left_widget)
        self.hint_button.setObjectName(u"hint_button")
        self.hint_button.setEnabled(False)

        self.button_layout.addWidget(self.hint_button)


        self.left_layout.addLayout(self.button_layout)


        self.main_layout.addWidget(self.left_widget)

        self.right_widget = QWidget(self.centralwidget)
        self.right_widget.setObjectName(u"right_widget")
        self.right_widget.setMinimumSize(QSize(200, 0))
        self.right_widget.setMaximumSize(QSize(200, 16777215))
        self.right_layout = QVBoxLayout(self.right_widget)
        self.right_layout.setObjectName(u"right_layout")
        self.difficulty_label = QLabel(self.right_widget)
        self.difficulty_label.setObjectName(u"difficulty_label")

        self.right_layout.addWidget(self.difficulty_label)

        self.difficulty_combo = QComboBox(self.right_widget)
        self.difficulty_combo.addItem("")
        self.difficulty_combo.addItem("")
        self.difficulty_combo.addItem("")
        self.difficulty_combo.setObjectName(u"difficulty_combo")

        self.right_layout.addWidget(self.difficulty_combo)

        self.volume_label = QLabel(self.right_widget)
        self.volume_label.setObjectName(u"volume_label")

        self.right_layout.addWidget(self.volume_label)

        self.volume_slider = QSlider(self.right_widget)
        self.volume_slider.setObjectName(u"volume_slider")
        self.volume_slider.setMinimum(0)
        self.volume_slider.setMaximum(100)
        self.volume_slider.setValue(50)
        self.volume_slider.setOrientation(Qt.Horizontal)

        self.right_layout.addWidget(self.volume_slider)

        self.image_label = QLabel(self.right_widget)
        self.image_label.setObjectName(u"image_label")
        self.image_label.setMinimumSize(QSize(0, 200))
        self.image_label.setStyleSheet(u"border: 1px solid #ccc; margin-top: 20px;")
        self.image_label.setAlignment(Qt.AlignCenter)

        self.right_layout.addWidget(self.image_label)


        self.main_layout.addWidget(self.right_widget)

        MainWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"\u731c\u5355\u8bcd\u6e38\u620f", None))
        self.word_label.setText(QCoreApplication.translate("MainWindow", u"\u70b9\u51fb\u5f00\u59cb\u6309\u94ae\u5f00\u59cb\u6e38\u620f", None))
        self.input_label.setText(QCoreApplication.translate("MainWindow", u"\u8f93\u5165\u5355\u8bcd\uff1a", None))
        self.input_line.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\u8bf7\u8f93\u5165\u731c\u6d4b\u7684\u5355\u8bcd", None))
        self.start_button.setText(QCoreApplication.translate("MainWindow", u"\u5f00\u59cb", None))
        self.hint_button.setText(QCoreApplication.translate("MainWindow", u"\u63d0\u793a", None))
        self.difficulty_label.setText(QCoreApplication.translate("MainWindow", u"\u96be\u5ea6\u9009\u62e9\uff1a", None))
        self.difficulty_combo.setItemText(0, QCoreApplication.translate("MainWindow", u"easy", None))
        self.difficulty_combo.setItemText(1, QCoreApplication.translate("MainWindow", u"medium", None))
        self.difficulty_combo.setItemText(2, QCoreApplication.translate("MainWindow", u"hard", None))

        self.volume_label.setText(QCoreApplication.translate("MainWindow", u"\u97f3\u91cf\u8c03\u8282\uff1a", None))
        self.image_label.setText(QCoreApplication.translate("MainWindow", u"\u52b1\u5fd7\u56fe\u7247", None))
