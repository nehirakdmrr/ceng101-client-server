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
#Close the socket 
client_socket.close()
