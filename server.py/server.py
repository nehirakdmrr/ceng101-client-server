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
conn, adrr = server_socket.accept()
print(f"Connected by: {addr}")
conn.sendall("Welcome to the addition server!".encode("utf-8"))
