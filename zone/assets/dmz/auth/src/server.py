import hashlib
import socket
import secrets
import os
import hmac
import time
import json
import datetime
import zoneinfo

import numpy as np
from Crypto.Cipher import AES
from ovsdbapp.backend.ovs_idl import connection
from ovsdbapp.backend.ovs_idl import idlutils
from ovsdbapp.schema.ovn_northbound import impl_idl
from ovs.db import idl


HOST = '0.0.0.0'
PORT = 30000


def np2bytes(np_data: np.ndarray):
    return np.packbits((np_data == 1).astype(np.uint8)).tobytes()


def bytes2np(bytes_data: bytes):
    return np.where(np.unpackbits(np.frombuffer(bytes_data, dtype=np.uint8)), 1, -1)


def hkdf(input_bytes: bytes, salt: bytes, length: int = 32):
    return hashlib.pbkdf2_hmac('sha256', input_bytes, salt, 100000, dklen=length)


challenges = []
responses = None


def read_challenges_responses(uuid: str):
    global challenges, responses

    with open(os.path.join('challenges', uuid), 'rb') as f:
        while True:
            chal = f.read(8)
            if len(chal) == 0:
                break
            challenges.append(chal)
    with open(os.path.join('responses', uuid), 'rb') as f:
        responses = bytes2np(f.read())


with open('AES.key') as f:
    aes_key = bytes.fromhex(f.read().strip())


def get_challenges_responses():
    idxs = set()
    while len(idxs) < 128:
        n = secrets.randbelow(1 << 15)
        idxs.add(n)
    idxs = list(idxs)

    chals = []
    resps = []
    for idx in idxs:
        chals.append(challenges[idx])
        resps.append(responses[idx])
    return chals, np.array(resps)


with socket.socket(socket.AF_INET, socket.SOCK_STREAM, 0) as sock:
    sock.bind((HOST, PORT))
    sock.listen(1)

    while True:
        conn, addr = sock.accept()
        ts = datetime.datetime.now(zoneinfo.ZoneInfo('Asia/Taipei')).strftime("%Y:%m:%d %H:%M:%S")
        with conn:
            try:
                client_uuid = conn.recv(32).decode()
                read_challenges_responses(client_uuid)
                chals, resps = get_challenges_responses()
                iv = secrets.token_bytes(16)
                aes = AES.new(aes_key, AES.MODE_CBC, iv=iv)
                conn.sendall(iv + aes.encrypt(b''.join(chals)))

                recv = conn.recv(48)
                salt, client_mac = recv[:16], recv[16:]

                key = hkdf(np2bytes(resps), salt)
                correct_mac = hmac.new(key, b''.join(chals), hashlib.sha256).digest()
                if hmac.compare_digest(client_mac, correct_mac):
                    schema_helper = idlutils.get_schema_helper('tcp:172.19.0.1:6641', 'OVN_Northbound')
                    schema_helper.register_all()
                    ovn_idl = idl.Idl('tcp:172.19.0.1:6641', schema_helper)
                    conn = connection.Connection(idl=ovn_idl, timeout=60)
                    ovn_api = impl_idl.OvnNbApiIdlImpl(conn)
                    for i in range(10):
                        ovn_idl.run()
                        if ovn_idl.has_ever_connected():
                            break
                        time.sleep(1)
                    ovn_api.acl_add(
                        switch='intra-sw', direction='to-lport', priority=6000,
                        match=f'ip4.src=={addr[0]} && ip4.dst==192.168.0.0/24', action='allow-related'
                    ).execute(check_error=True)
                    print(json.dumps({'client_uuid': client_uuid, 'status': 'Success', 'ip': addr[0], 'port': addr[1], 'ts': ts}), flush=True)
                else:
                    print(json.dumps({'client_uuid': client_uuid, 'status': 'Failed', 'ip': addr[0], 'port': addr[1], 'ts': ts}), flush=True)
            except Exception as e:
                print(json.dumps({'client_uuid': client_uuid, 'status': 'Failed', 'ip': addr[0], 'port': addr[1], 'ts': ts}), flush=True)
