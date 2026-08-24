from socket import *
import sys

serverSocket = socket(AF_INET, SOCK_STREAM)

serverSocket.bind(('192.168.172.1', 6796))
serverSocket.listen(1) 

while True:
    print('Ready to serve...')
    connectionSocket, addr = serverSocket.accept()

    try:
        message = connectionSocket.recv(1024).decode()
        
        if not message:
            connectionSocket.close()
            continue

        filename = message.split()[1]

        with open(filename[1:], 'r') as f:
            outputdata = f.read()

        connectionSocket.send("HTTP/1.1 200 OK\r\n".encode())
        connectionSocket.send("Content-Type: text/html\r\n\r\n".encode())

        for i in range(0, len(outputdata)):
            connectionSocket.send(outputdata[i].encode())
        
    except IOError:
        connectionSocket.send("HTTP/1.1 404 Not Found\r\n".encode())
        connectionSocket.send("Content-Type: text/html\r\n\r\n".encode())
        connectionSocket.send("<html><head></head><body><h1>404 Not Found</h1></body></html>\r\n".encode())

    finally:
        connectionSocket.close()

serverSocket.close()
sys.exit()  