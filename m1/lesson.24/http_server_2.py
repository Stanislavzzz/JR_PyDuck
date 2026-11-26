import socket


HTTP_HOST = "127.0.0.1"
HTTP_PORT = 5002

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
    server_socket.bind((HTTP_HOST, HTTP_PORT))
    server_socket.listen(10)
    print(f"Сервер запущен на http://{HTTP_HOST}:{HTTP_PORT}")

    client_socket, client_address = server_socket.accept()
    print(f"Клиентский сокет {client_socket=}")

    with client_socket:
        print(f"Подключение от {client_address=}")
        request = client_socket.recv(1024)
        request_text = request.decode("utf-8")
        print(f"Запрос от клиента:\n{request_text}")
        print("*" * 50)
        request_lines = request_text.split("\r\n")
        print(f"Запрос от клиента в виде строк:\n{request_lines=}")
        print("*" * 50)
        request_line = request_lines[0]
        print(f"Стартовая строка запроса:\n{request_line=}")
        print("*" * 50)
        method, path, protocol = request_line.split()
        print(f"Метод: {method=}")
        print(f"Путь: {path=}")
        print(f"Протокол: {protocol=}")

        print("*" * 50)

        if path == '/':

            response = (
                "HTTP/1.1 200 OK\n"
                "Content-Type: text/html; charset=utf-8\n"
                "\r\n"
                "<h1>Hello, World!</h1>"
            )

        elif path == '/' and method == 'POST':
            response = (
                "HTTP/1.1 201 OK\n"
                "Content-Type: text/html; charset=utf-8\n"
                "\r\n"
                "<h1>Hello, POST!</h1>"
            )

        elif path == '/images' and method == 'GET':
            response = (
                "HTTP/1.1 201 OK\n"
                "Content-Type: text/html; charset=utf-8\n"
                "\r\n"
                "<h1>Images, GET!</h1>"
            )

        elif path == '/images' and method == 'POST':
            response = (
                "HTTP/1.1 201 OK\n"
                "Content-Type: text/html; charset=utf-8\n"
                "\r\n"
                "<h1>Images, POST!</h1>"
            )

        client_socket.sendall(response.encode())
        print(f"Ответ отправлен клиенту {client_address=}\n {response=}")

    # while True:
    #     client_socket, client_address = server_socket.accept()
    #     print(f"Подключение от {client_address}")
    #     client_socket.close()