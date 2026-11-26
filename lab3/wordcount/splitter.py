import pickle
import time

import zmq

import constWC

with open(constWC.SENTENCES_FILE, "r") as f:
    sentences = f.readlines()

context = zmq.Context()

socket = context.socket(zmq.PUSH)
address = f"tcp://{constWC.HOST}:{constWC.SPLITTER_PORT}"
socket.bind(address)

time.sleep(1)  # wait to allow all connections to be set up

for sentence in sentences:
    socket.send(pickle.dumps(sentence))
