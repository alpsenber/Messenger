from PySide6.QtWidgets import QMainWindow
from ui_login import Ui_MainWindow
from chat_client import ChatClient
from chat_window import ChatWindow
from shared.protocol import MessageType
from PySide6.QtWidgets import QMessageBox

HOST = "127.0.0.1"
PORT = 5000

class LoginWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.setWindowTitle("Вход")
        self.client = ChatClient()

        self.client.message_received.connect(
            self.handle_server_message
        )

        self.ui.connectButton.clicked.connect(
            self.connect_clicked
        )

        self.ui.usernameLineEdit.returnPressed.connect(
            self.connect_clicked
        )

    def connect_clicked(self):
        username = self.ui.usernameLineEdit.text().strip()

        if not username:
            return

        self.client.connect(HOST, PORT, username)

    def handle_server_message(self, message):
        msg_type = message.get("type")
        if msg_type == MessageType.CONNECT_OK:
            self.chat_window = ChatWindow(self.client)
            self.chat_window.show()
            self.close()
        elif msg_type == MessageType.ERROR:
            QMessageBox.warning(
                self,
                "Ошибка",
                message["text"]
            )