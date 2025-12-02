"""-----------------------------------------------------------------------------------------------------------------------------------
NAOImage.py
-----------------------------------------------------------------------------------------------------------------------------------"""

'''+++++++++++++
External imports
+++++++++++++'''
import pickle
import struct
import socket

'''+++++++++++++
Project imports
+++++++++++++'''
from Model.business.Camera import Camera


class NAOImage(Camera):
    def __init__(self):
        self.client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.host_ip = '127.0.1.1'
        self.port = 9999
        self.client_socket.connect((self.host_ip, self.port))  # a tuple

    def getFrame(self):
        data = b""
        payload_size = struct.calcsize("Q")

        while len(data) < payload_size:
            packet = self.client_socket.recv(4 * 1024)  # 4K
            if not packet: break
            data += packet

        packed_msg_size = data[:payload_size]
        data = data[payload_size:]
        msg_size = struct.unpack("Q", packed_msg_size)[0]

        while len(data) < msg_size:
            data += self.client_socket.recv(4 * 1024)

        frame_data = data[:msg_size]
        # data = data[msg_size:]
        frame = pickle.loads(frame_data, encoding='latin1')
        return frame

    def closeSocket(self):
        self.client_socket.close()