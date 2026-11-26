import pickle
import sys
import time
import zlib

import zmq

import constWC

me = str(sys.argv[1])

address_splitter = f"tcp://{constWC.HOST}:{constWC.SPLITTER_PORT}"
address_reducer1 = f"tcp://{constWC.HOST}:{constWC.REDUCER1_PORT}"
address_reducer2 = f"tcp://{constWC.HOST}:{constWC.REDUCER2_PORT}"

context = zmq.Context()
socket_pull = context.socket(zmq.PULL)
socket_pull.connect(address_splitter)

socket_reducer1 = context.socket(zmq.PUSH)
socket_reducer1.connect(address_reducer1)

socket_reducer2 = context.socket(zmq.PUSH)
socket_reducer2.connect(address_reducer2)

time.sleep(1)
print(f"Mapper {me} started.")

while True:
    sentence = pickle.loads(socket_pull.recv())
    words = [word.strip('.,!?;:"()[]').lower() for word in sentence.split()]
    for word in words:
        reducer_index = zlib.crc32(word.encode()) % 2
        if reducer_index == 0:
            socket_reducer1.send(pickle.dumps(word))
        else:
            socket_reducer2.send(pickle.dumps(word))