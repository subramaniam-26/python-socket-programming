import socket
import argparse
host='localhost'
data_payload=2048
def echo_server(port):
	soc_obj=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
	server_addr=(host,port)
	print("Echo server available on address: %s",server_addr)
	soc_obj.bind(server_addr)
	soc_obj.listen(5)
	client,address=soc_obj.accept()
	data=client.recv(data_payload)
	if data:
		client.send(data)
		print("sent %s bytes back to %s"%(data,address))
	client.close()
if __name__=='__main__':
	parser=argparse.ArgumentParser()
	parser.add_argument('--port',action="store",type=int,required=True)
	given_args=parser.parse_args()
	port=given_args.port
	echo_server(port)