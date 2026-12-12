import socket
host='localhost'
port=5000
client=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
client.connect((host,port))
message=b"Hello world"
client.sendall(message)
data=client.recv(2048)
print("received in client:", data.decode())
