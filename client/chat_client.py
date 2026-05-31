import socket
import threading
import json
from PySide6.QtCore import QObject, Signal

class ChatClient(QObject):
    message_received = Signal(dict)
    def __init__(self):
        super().__init__()
        self.sock = None
        self.username = None

    def connect(self, host, port, username):
        self.username = username
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.sock.connect((host, port))

        # отправка connect
        self.send({
            "type": "connect",
            "username": username
        })

        # поток приема сообщений
        thread = threading.Thread(
            target=self.receive_loop,
            daemon=True
        )
        thread.start()

    def send(self, data):
        message = json.dumps(data) + "\n"
        self.sock.sendall(message.encode("utf-8"))

    def receive_loop(self):
        buffer = ""
        while True:
            data = self.sock.recv(4096)
            if not data:
                break
            buffer += data.decode("utf-8")
            while "\n" in buffer:
                raw, buffer = buffer.split("\n", 1)
                if not raw.strip():
                    continue
                message = json.loads(raw)
                # передача в Qt
                self.message_received.emit(message)

    def send_message(self, receiver, text):
        self.send({
            "type": "message",
            "sender": self.username,
            "receiver": receiver,
            "text": text
        })

    def get_users(self):
        self.send({
            "type": "get_users"
        })

    def get_history(self, receiver):
        self.send({
            "type": "get_history",
            "user_1": self.username,
            "user_2": receiver
        })

    def disconnect(self):
        pass