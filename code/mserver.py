from socket import *
import sys
import threading

def header(connectionSocket, status_code):
    if status_code == 200:
        connectionSocket.send("HTTP/1.1 200 OK\r\n".encode())
    elif status_code == 404:
        connectionSocket.send("HTTP/1.1 404 Not Found\r\n".encode())
    connectionSocket.send("Content-Type: text/html\r\n\r\n".encode())

def file(connectionSocket, content):
    for piece in content:
        connectionSocket.send(piece.encode())
    connectionSocket.send("\r\n".encode())

def read(filename):
    try:
        with open(filename, 'r') as file:
            return file.read()
    except IOError:
        return None

def solve(connectionSocket, addr):
    try:
        
        message = connectionSocket.recv(1024).decode()
        print(f"Received message from {addr}: {message}")

        if not message:
            connectionSocket.close()
            return
        requested_file = message.split()[1].lstrip('/')

        content = read(requested_file)

        if content is not None:
            
            header(connectionSocket, 200)
            file(connectionSocket, content)
        else:
           
            header(connectionSocket, 404)
            file(connectionSocket, "<html><head></head><body><h1>404 Not Found</h1></body></html>")

    except Exception as error:
        print(f"Error handling request from {addr}: {error}")

    finally:
        connectionSocket.close()

def help():
    serverSocket = server_call()
    print('Ready to serve...')

    while True:
        connectionSocket, addr = serverSocket.accept()
        print(f"Connection from {addr}")
        thread = threading.Thread(target=solve, args=(connectionSocket, addr))
        thread.start()

def server_call():
    serverSocket = socket(AF_INET, SOCK_STREAM)
    serverSocket.bind(('192.168.172.1', 6795))
    serverSocket.listen(5)
    return serverSocket

def run_server():
    help()

if __name__ == "__main__":
    run_server()