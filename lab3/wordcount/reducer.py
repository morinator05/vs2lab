import pickle
import sys

import zmq

import constWC

me = str(sys.argv[1])

address = f"tcp://{constWC.HOST}:{getattr(constWC, f'REDUCER{me}_PORT')}"

context = zmq.Context()
socket = context.socket(zmq.PULL)
socket.bind(address)

word_counts = {}

while True:
    word = pickle.loads(socket.recv())
    if word in word_counts:
        word_counts[word] += 1
    else:
        word_counts[word] = 1

    print(f"Reducer {me}: {word} -> {word_counts[word]}")
