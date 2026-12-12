import socket
client=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
hostname='localhost'
port=5000
server_addr=(hostname,port)


data="Hello WORld!"
client.sendto(data.encode('utf-8'),server_addr)
data,address=client.recvfrom(2048)
print(data.decode())