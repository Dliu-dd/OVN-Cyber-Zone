import hashlib
import socket
import secrets
import hmac

import numpy as np
from pypuf.simulation import InterposePUF
from Crypto.Cipher import AES


HOST = 'auth.project.com'
PORT = 30000
UUID = '14e71811f4f745388179ac45af6a2b88'
SEED = 211635352


def np2bytes(np_data: np.ndarray):
    return np.packbits((np_data == 1).astype(np.uint8)).tobytes()


def bytes2np(bytes_data: bytes):
    return np.where(np.unpackbits(np.frombuffer(bytes_data, dtype=np.uint8)), 1, -1)


def hkdf(input_bytes, salt, length=32):
    return hashlib.pbkdf2_hmac('sha256', input_bytes, salt, 100000, dklen=length)


with open('AES.key') as f:
    aes_key = bytes.fromhex(f.read().strip())

puf = InterposePUF(n=64, k_up=8, k_down=8, seed=SEED)

with socket.create_connection((HOST, PORT)) as sock:
    sock.send(UUID.encode())
    recv = sock.recv(1040)
    iv, recv = recv[:16], recv[16:]
    aes = AES.new(aes_key, AES.MODE_CBC, iv=iv)
    recv = aes.decrypt(recv)
    chals = []
    for i in range(0, 1024, 8):
        chals.append(bytes2np(recv[i: i + 8]))
    resps = puf.eval(np.array(chals))
    salt = secrets.token_bytes(16)
    key = hkdf(np2bytes(resps), salt)
    mac = hmac.new(key, recv, hashlib.sha256).digest()
    sock.sendall(salt + mac)
