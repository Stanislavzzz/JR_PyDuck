import socket


HTTP_HOST = "127.0.0.1"
HTTP_PORT = 5000

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
    server_socket.bind((HTTP_HOST, HTTP_PORT))
    server_socket.listen(10)
    print(f"Сервер запущен на http://{HTTP_HOST}:{HTTP_PORT}")

    client_socket, client_address = server_socket.accept()
    print(f"Клиентский сокет {client_socket=}")

    with client_socket:
        print(f"Подключение от {client_address=}")
        request = client_socket.recv(1024)
        print(f"Запрос от клиента: {request.decode()}")

        response = (
            "HTTP/1.1 200 OK\n"
            "Content-Type: text/html; charset=utf-8\n"
            "\r\n"
            "<h1>Hello, World!</h1>"
        )

        client_socket.sendall(response.encode())
        print(f"Ответ отправлен клиенту {client_address=}\n {response=}")

    # while True:
    #     client_socket, client_address = server_socket.accept()
    #     print(f"Подключение от {client_address}")
    #     client_socket.close()