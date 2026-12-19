import socket
#Define host and port
HOST= "127.0.0.1"   
PORT = 5000
#Create a TCP socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
#Bind to address and listen for connections
server_socket.bind((HOST, PORT))
server_socket.listen(1)
print(f"Server listening on {HOST}:{PORT}...")
conn, addr = server_socket.accept()
print(f"Connected by: {addr}")
conn.sendall("Welcome to the addition server!".encode("utf-8"))
#Ask for the first number
conn.sendall("Please enter the first number: ".encode("utf-8"))
num1 = float(conn.recv(1024).decode("utf-8"))
#Ask for the second number
conn.sendall("Please enter the second number: ".encode("utf-8"))
num2 = float(conn.recv(1024).decode("utf-8"))
#Calculate the sum on the server
result = num1 + num2
print(f"Received numbers: {num1} and {num2} -> Result: {result}")
#Send the result back to the client:
conn.sendall(f"Result: {num1} + {num2} = {result}".encode("utf-8"))
#Close the connections
conn.close()
server_socket.close()
print("Client connection closed.")