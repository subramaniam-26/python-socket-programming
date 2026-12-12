import socket
import argparse
host='localhost'
def echo_server(port):
	soc_obj=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
	server_addr=(host,port)
	soc_obj.bind(server_addr)
	while True:
		data,address=soc_obj.recvfrom(2048)
		print("received %s bytes from address %s"%(len(data),address))
		print(data)
		if data:
			sent=soc_obj.sendto(data,address)
			print("sent %s bytes back to address %s"%(sent,address))
if __name__=='__main__':
	parser=argparse.ArgumentParser()
	parser.add_argument("--port",action="store",dest="portno",type=int,required=True)
	given_args=parser.parse_args()
	port=given_args.portno
	echo_server(port)