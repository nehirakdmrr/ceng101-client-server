import socket

# Server IP address and port
HOST = "127.0.0.1"
PORT = 5000
# Create a TCP socket, bind it to the address, and start listening
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((HOST, PORT))
server_socket.listen()
print(f"Server listening on {HOST}:{PORT}...")
# Wait for a client to connect and accept the connection
conn, addr = server_socket.accept()
print(f"Connected by: {addr}")
# Ask for a number until the client enters a valid one
def get_number(conn, prompt_message):
    while True:
        conn.sendall(prompt_message.encode("utf-8"))
        data = conn.recv(1024).decode("utf-8").strip()
        try:
            return float(data)
        except ValueError:
            # Notify the client if the input is not a number
            conn.sendall("INVALID".encode("utf-8"))
# Send a welcome message to the client
conn.sendall("Welcome to the addition server!\n".encode("utf-8"))
# Get two valid numbers from the client
num1 = get_number(conn, "Please enter the first number: ")
num2 = get_number(conn, "Please enter the second number: ")
# Calculate the sum and send the result back
result = num1 + num2
print(f"Received numbers: {num1} and {num2} -> Result: {result}")
conn.sendall(f"Result: {num1} + {num2} = {result}".encode("utf-8"))
# Close the client and server sockets
conn.close()
server_socket.close()
print("Client connection closed.")
