# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'chat.ui'
##
## Created by: Qt User Interface Compiler version 6.11.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QLabel, QLineEdit,
    QListWidget, QListWidgetItem, QMainWindow, QMenuBar,
    QPushButton, QSizePolicy, QStatusBar, QTextEdit,
    QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(800, 600)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.horizontalLayoutWidget = QWidget(self.centralwidget)
        self.horizontalLayoutWidget.setObjectName(u"horizontalLayoutWidget")
        self.horizontalLayoutWidget.setGeometry(QRect(80, 10, 611, 121))
        self.horizontalLayout = QHBoxLayout(self.horizontalLayoutWidget)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.messengerLabel = QLabel(self.horizontalLayoutWidget)
        self.messengerLabel.setObjectName(u"messengerLabel")
        font = QFont()
        font.setPointSize(28)
        font.setBold(True)
        self.messengerLabel.setFont(font)
        self.messengerLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout.addWidget(self.messengerLabel)

        self.verticalLayoutWidget = QWidget(self.centralwidget)
        self.verticalLayoutWidget.setObjectName(u"verticalLayoutWidget")
        self.verticalLayoutWidget.setGeometry(QRect(80, 140, 161, 391))
        self.verticalLayout = QVBoxLayout(self.verticalLayoutWidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.onlineUsersLabel = QLabel(self.verticalLayoutWidget)
        self.onlineUsersLabel.setObjectName(u"onlineUsersLabel")
        font1 = QFont()
        font1.setPointSize(12)
        self.onlineUsersLabel.setFont(font1)
        self.onlineUsersLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout.addWidget(self.onlineUsersLabel)

        self.usersList = QListWidget(self.verticalLayoutWidget)
        self.usersList.setObjectName(u"usersList")

        self.verticalLayout.addWidget(self.usersList)

        self.verticalLayoutWidget_2 = QWidget(self.centralwidget)
        self.verticalLayoutWidget_2.setObjectName(u"verticalLayoutWidget_2")
        self.verticalLayoutWidget_2.setGeometry(QRect(280, 140, 411, 391))
        self.verticalLayout_2 = QVBoxLayout(self.verticalLayoutWidget_2)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.chatLabel = QLabel(self.verticalLayoutWidget_2)
        self.chatLabel.setObjectName(u"chatLabel")
        self.chatLabel.setFont(font1)
        self.chatLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_2.addWidget(self.chatLabel)

        self.chatText = QTextEdit(self.verticalLayoutWidget_2)
        self.chatText.setObjectName(u"chatText")
        self.chatText.setReadOnly(True)

        self.verticalLayout_2.addWidget(self.chatText)

        self.messageText = QLabel(self.verticalLayoutWidget_2)
        self.messageText.setObjectName(u"messageText")
        self.messageText.setFont(font1)

        self.verticalLayout_2.addWidget(self.messageText)

        self.messageLineEdit = QLineEdit(self.verticalLayoutWidget_2)
        self.messageLineEdit.setObjectName(u"messageLineEdit")

        self.verticalLayout_2.addWidget(self.messageLineEdit)

        self.sendButton = QPushButton(self.verticalLayoutWidget_2)
        self.sendButton.setObjectName(u"sendButton")
        self.sendButton.setFont(font1)

        self.verticalLayout_2.addWidget(self.sendButton)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 800, 33))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.messengerLabel.setText(QCoreApplication.translate("MainWindow", u"\u041c\u0435\u0441\u0441\u0435\u043d\u0434\u0436\u0435\u0440", None))
        self.onlineUsersLabel.setText(QCoreApplication.translate("MainWindow", u"\u041f\u043e\u043b\u044c\u0437\u043e\u0432\u0430\u0442\u0435\u043b\u0438 \u043e\u043d\u043b\u0430\u0439\u043d", None))
        self.chatLabel.setText(QCoreApplication.translate("MainWindow", u"\u0427\u0430\u0442", None))
        self.messageText.setText(QCoreApplication.translate("MainWindow", u"\u0421\u043e\u043e\u0431\u0449\u0435\u043d\u0438\u0435:", None))
        self.sendButton.setText(QCoreApplication.translate("MainWindow", u"\u041e\u0442\u043f\u0440\u0430\u0432\u0438\u0442\u044c", None))
    # retranslateUi

