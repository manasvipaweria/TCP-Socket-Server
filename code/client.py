import sys
from socket import *

def run_http_client(server_host, server_port, filename):
    try:
        clientSocket = socket(AF_INET, SOCK_STREAM)
        
        clientSocket.connect((server_host, int(server_port)))

        request_line = f"GET /{filename} HTTP/1.1\r\n"
        host_header = f"Host: {server_host}\r\n"
        connection_header = "Connection: close\r\n\r\n"
        http_request = request_line + host_header + connection_header

        clientSocket.send(http_request.encode())

        response = clientSocket.recv(4096).decode()
        
        print("Server Response:")
        print(response)

        clientSocket.close()

    except Exception as e:
        print(f"An error occurred: {e}")
        if clientSocket:
            clientSocket.close()

if __name__ == "__main__":
    if len(sys.argv) != 4:
        print("Usage: client.py server_host server_port filename")
    else:
        server_host = sys.argv[1]
        server_port = sys.argv[2]
        filename = sys.argv[3]
        run_http_client(server_host, server_port, filename)
