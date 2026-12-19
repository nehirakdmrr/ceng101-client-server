README.md

# Client-Server Addition Application

**Name:** Nehir Ilgın Akdemir  
**Student ID:** 250444060

## How to Run
1. Open two separate terminal windows.
2. In the first terminal, start the server:
   `python server.py`
3. In the second terminal, start the client:
   `python client.py`
4. Enter two numbers in the client terminal. The server calculates the sum and sends the result back.

## Questions

### 1. What do `bind`, `listen`, and `accept` do on the server side?
- **`bind`**: It connects the server to a specific IP address and port.
- **`listen`**: It makes the server wait for incoming client connections.
- **`accept`**: It waits for a client to connect and accepts the connection.

### 2. What happens if the client tries to connect while the server is not running?
When I try to run the client without starting the server, I get a `ConnectionRefusedError: [WinError 10061]` error. This happens because there is no running server to accept the connection.

### 3. What happens if a second client tries to connect while the server is talking to the first client?
When the first client connects to the server and waits without entering any numbers, the second client cannot get a response immediately. It has to wait because the server is busy communicating with the first client. After the first client finishes, the server can accept the next client.