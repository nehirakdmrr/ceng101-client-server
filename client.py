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
#Receive prompt and send the first number
prompt1 = client_socket.recv(1024).decode("utf-8")
num1 = input(f"Server: {prompt1}")
client_socket.sendall(num1.encode("utf-8"))
#Receive prompt and send the second number
prompt2 = client_socket.recv(1024).decode("utf-8")
num2 = input(f"Server: {prompt2}")
client_socket.sendall(num2.encode("utf-8"))
#Receive and print the result
result = client_socket.recv(1024).decode("utf-8")
print(f"Server: {result}")
print("Connection closed.")
#Close the socket 
client_socket.close()
