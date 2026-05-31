from PySide6.QtWidgets import QMainWindow
from ui_chat import Ui_MainWindow

class ChatWindow(QMainWindow):
    def __init__(self, client):
        super().__init__()

        self.client = client
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.setWindowTitle("Мессенджер")
        self.chats = {}

        # callback
        self.client.message_received.connect(
            self.handle_message
        )
        self.ui.sendButton.clicked.connect(
            self.send_message
        )
        self.ui.messageLineEdit.returnPressed.connect(
            self.send_message
        )
        self.ui.usersList.itemClicked.connect(
            self.select_user
        )

        self.current_receiver = None

        # запрос пользователей
        self.client.get_users()

    def handle_message(self, message):
        msg_type = message.get("type")
        if msg_type == "message":
            sender = message["sender"]
            text = message["text"]

            if sender not in self.chats:
                self.chats[sender] = []

            self.chats[sender].append(f'[{sender}] {text}')

            if sender == self.current_receiver:
                self.refresh_chat()

        elif msg_type == "user_list":
            self.ui.usersList.clear()

            for user in message["users"]:
                if user == self.client.username:
                    continue
                self.ui.usersList.addItem(user)

        elif msg_type == "history":
            self.chats[self.current_receiver] = []
            for msg in message["messages"]:
                text = f'[{msg['sender']}] {msg['text']}'
                self.chats[self.current_receiver].append(text)
            self.refresh_chat()

    def select_user(self, item):
        self.current_receiver = item.text()

        self.setWindowTitle(
            f'Мессенджер - Чат с {self.current_receiver}'
        )
        self.client.get_history(self.current_receiver)
        self.refresh_chat()

    def send_message(self):
        text = self.ui.messageLineEdit.text().strip()

        if not text or not self.current_receiver:
            return

        self.client.send_message(
            self.current_receiver,
            text
        )

        if self.current_receiver not in self.chats:
            self.chats[self.current_receiver] = []
        self.chats[self.current_receiver].append(f'[я] {text}')
        self.refresh_chat()

        self.ui.messageLineEdit.clear()
        self.ui.messageLineEdit.setFocus()

    def refresh_chat(self):
        self.ui.chatText.clear()
        if not self.current_receiver:
            return
        history = self.chats.get(
            self.current_receiver,
            []
        )
        for message in history:
            self.ui.chatText.append(message)