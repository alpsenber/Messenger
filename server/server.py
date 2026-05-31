import sys
import socket
import threading
import json
from shared.protocol import MessageType
from shared.network_utils import send_json
from database import init_db, save_message, get_chat_history

HOST = "127.0.0.1"
PORT = 5000

clients = {}
clients_lock = threading.Lock()

def broadcast_user_list():

    with clients_lock:
        users = list(clients.keys())

        data = {
            "type": "user_list",
            "users": users
        }

        for client_socket in clients.values():
            send_json(client_socket, data)

def handle_client(client_socket, address):
    print(f'Новое подключение: {address}')
    username = None
    try:
        buffer = ""
        while True:
            data = client_socket.recv(4096)
            if not data:
                break
            buffer += data.decode("utf-8")
            while "\n" in buffer:
                raw_message, buffer = buffer.split("\n", 1)
                if not raw_message.strip():
                    continue
                message = json.loads(raw_message)
                message_type = message.get("type")
                # Подключение пользователя
                if message_type == MessageType.CONNECT:
                    username = message["username"]

                    with clients_lock:
                        if username in clients:
                            send_json(
                                client_socket,
                                {
                                    "type": "error",
                                    "text": "Имя пользователя уже занято"
                                }
                            )
                            return
                        clients[username] = client_socket

                    send_json(
                        client_socket,
                        {
                            "type": MessageType.CONNECT_OK
                        }
                    )

                    broadcast_user_list()
                    print(f'Пользователь {username} вошел')

                    send_json(
                        client_socket,
                        {
                            "type": "system",
                            "text": f'Добро пожаловать, {username}'
                        }
                    )
                    # Личное сообщение
                elif message_type == MessageType.MESSAGE:
                    sender = message["sender"]
                    receiver = message["receiver"]
                    text = message["text"]

                    save_message(sender, receiver, text)

                    print(f'{sender} -> {receiver}: {text}')
                    with clients_lock:
                        target_socket = clients.get(receiver)
                    if target_socket:
                        send_json(
                            target_socket,
                            {
                                "type": "message",
                                "sender": sender,
                                "text": text
                            }
                        )
                elif message_type == MessageType.GET_USERS:
                    with clients_lock:
                        users = list(clients.keys())
                        send_json(
                            client_socket,
                            {
                                "type": "user_list",
                                "users": users
                            }
                        )
                elif message_type == MessageType.GET_HISTORY:
                    user_1 = message["user_1"]
                    user_2 = message["user_2"]
                    rows = get_chat_history(user_1, user_2)
                    history = []
                    for sender, receiver, text, created_at in rows:
                        history.append({
                            "sender": sender,
                            "text": text,
                            "created_at": str(created_at)
                        })
                    send_json(
                        client_socket,
                        {
                            "type": MessageType.HISTORY,
                            "messages": history
                        }
                    )
                else:
                        send_json(
                            client_socket,
                            {
                                "type": "error",
                                "text": f'Пользователь {receiver} не найден'
                            }
                        )
    except Exception as e:
        print(f'Ошибка: {e}')
    finally:
        if username:
            with clients_lock:
                clients.pop(username, None)
            broadcast_user_list()

            print(f'Пользователь {username} отключился')
        client_socket.close()

def start_server():
    init_db()

    server_socket = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
    )
    server_socket.bind((HOST, PORT))
    server_socket.listen()
    print(f'Сервер запущен: {HOST}:{PORT}')

    while True:
        client_socket, address = server_socket.accept()

        thread = threading.Thread(
            target=handle_client,
            args=(client_socket, address),
            daemon = True
        )
        thread.start()

if __name__ == "__main__":
    start_server()