import socket
#Define host and port
HOST = "127.0.0.1" 
PORT = 5000
#Create a TCP socket
client_socket = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
#Connect to the server
client_socket.connect((HOST, PORT))
print("Connected to the server.")
#Receive and print the welcome message:
welcome = client_socket.recv(1024).decode("utf-8")
print(f"Server: {welcome}")
# Receive prompts and handle validation for two numbers
while True:
    msg = client_socket.recv(1024).decode("utf-8")
    if not msg:
        break
    if msg.startswith("INVALID"):
        print("Server: Please enter a valid number.")
        # Handle case where the next prompt arrives in the same message
        rest = msg.replace("INVALID", "", 1)
        if rest:
            msg = rest
        else:
            msg = client_socket.recv(1024).decode("utf-8")
    if msg.startswith("Result:"):
        print(f"Server: {msg}")
        break
    user_input = input(f"Server: {msg}")
    client_socket.sendall(user_input.encode("utf-8"))
print("Connection closed.")
#Close the socket 
client_socket.close()
