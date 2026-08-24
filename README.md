# TCP-Socket-Server
A lightweight HTTP web server and client implemented in Python using TCP sockets. The project demonstrates how HTTP requests and responses work at the socket level, including client-server communication, file serving, HTTP status codes, and concurrent request handling.

## Contents
- **`code/server.py`**: A basic single-threaded HTTP server that listens for incoming connections and serves static files.
- **`code/mserver.py`**: A multi-threaded HTTP server capable of handling multiple client requests concurrently.
- **`code/client.py`**: An HTTP client that connects to the server and retrieves files using HTTP GET requests.
- **`report_a2.pdf`**: Project report detailing the implementation and testing of the servers and client.
- **`slide.pdf`**: Presentation slides for the project.

## Usage

### Running the Basic Server
```bash
python code/server.py
```
The server will start and listen on `192.168.172.1:6796`. (Note: You may need to change the IP address in the script to `localhost` or your machine's IP to run locally).

### Running the Multi-threaded Server
```bash
python code/mserver.py
```
This server starts on `192.168.172.1:6795` and handles concurrent client connections.

### Running the Client
```bash
python code/client.py <server_host> <server_port> <filename>
```
Example:
```bash
python code/client.py 192.168.172.1 6796 index.html
```

## Note
Ensure you have the correct IP address and port bindings in the server scripts before running them, as they are currently hardcoded.
