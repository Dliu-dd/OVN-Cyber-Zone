import uuid
from typing import Any

import docker
import docker.errors

from zone import database
from zone.utils import misc


client = docker.from_env()


def get_tempnet_short_id(txn: Any = None):
  need_commit = False
  if txn is None:
    need_commit = True
    txn = database.db_env.begin(write=True)
  try:
    tempnet = txn.get(b'network::tempnet')
    if tempnet is not None:
      return client.networks.get(tempnet.decode()).short_id
    tempnet = uuid.uuid4().hex
    txn.put(b'network::tempnet', tempnet.encode())
    tempnet_short_id = client.networks.create(name=tempnet).short_id
    misc.success(f'[Docker] Create Temp Network : {tempnet}')
    return tempnet_short_id
  finally:
    if need_commit:
      txn.commit()


def get_exportnet_short_id(txn: Any = None):
  need_commit = False
  if txn is None:
    need_commit = True
    txn = database.db_env.begin(write=True)
  try:
    exportnet = txn.get(b'network::exportnet')
    if exportnet is not None:
      return client.networks.get(exportnet.decode()).short_id
    exportnet = uuid.uuid4().hex
    txn.put(b'network::exportnet', exportnet.encode())
    exportnet_short_id = client.networks.create(name=exportnet).short_id
    misc.success(f'[Docker] Create Export Network : {exportnet}')
    return exportnet_short_id
  finally:
    if need_commit:
      txn.commit()


def clean_networks():
  with database.db_env.begin(write=True) as txn:
    tempnet = txn.get(b'network::tempnet')
    if tempnet is not None:
      try:
        network = client.networks.get(tempnet.decode())
        for container in client.api.inspect_network(tempnet.decode()).get('Containers').values():
          client.api.disconnect_container_from_network(container['Name'], network.id, force=True)
        network.remove()
        misc.warning(f'[Docker] Remove Temp Network : {tempnet.decode()}')
        txn.delete(b'network::tempnet')
      except docker.errors.NotFound:
        pass

    exportnet = txn.get(b'network::exportnet')
    if exportnet is not None:
      try:
        network = client.networks.get(exportnet.decode())
        for container in client.api.inspect_network(exportnet.decode()).get('Containers').values():
          client.api.disconnect_container_from_network(container['Name'], network.id, force=True)
        network.remove()
        misc.warning(f'[Docker] Remove Export Network : {exportnet.decode()}')
        txn.delete(b'network::exportnet')
      except docker.errors.NotFound:
        pass
