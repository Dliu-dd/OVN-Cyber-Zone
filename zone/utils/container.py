import json

import docker
import docker.errors

from zone import database
from zone.utils import network
from zone.utils import misc
from zone.utils import infra


client = docker.from_env()


def is_image_exist(image_tag: str):
  try:
    client.images.get(image_tag)
    return True
  except docker.errors.ImageNotFound:
    return False


def create_container(
  image_tag: str, name: str, mac_addr: str, ip_cidr: str, gateway: str, switch_name: str,
  dns: list[str] = ['1.1.1.1'], environment: dict[str, str] | None = None, export: bool = False,
  cmd: str | None = None):

  tempnet_short_id = network.get_tempnet_short_id()
  if export:
    fwdnet_short_id = network.get_exportnet_short_id()
  with database.db_env.begin(write=True) as txn:
    if txn.get(f'container::{name}'.encode()) is not None:
      misc.warning(f'[Docker] Container Already Exist : {name}')
      return

    container_info = {'export': export}

    networking_conf = client.api.create_networking_config({
      tempnet_short_id: client.api.create_endpoint_config(mac_address=mac_addr)
    })
    host_config = client.api.create_host_config(
      cap_add=['NET_ADMIN', 'NET_RAW'], dns=dns)
    container_id = client.api.create_container(
      image=image_tag, name=name, detach=True, environment=environment,
      networking_config=networking_conf, host_config=host_config)['Id']
    container = client.containers.get(container_id)
    container.start()
    if export:
      client.networks.get(fwdnet_short_id).connect(container)
      misc.success(f'[Docker] Export Container : {name}')
    container_info['id'] = container.id
    misc.success(f'[Docker] Create Container : {name}')

    veth = misc.run_shell_cmd(f'ip addr | grep "master br-{tempnet_short_id}"').split()[1].split('@')[0]
    misc.run_shell_cmd(f'sudo ip link set {veth} nomaster')
    container_info['veth'] = veth
    container.exec_run(f'ip addr flush eth0')
    container.exec_run(f'ip addr add {ip_cidr} dev eth0')
    container.exec_run('ip route del default')
    container.exec_run(f'ip route add default via {gateway}')
    if cmd is not None:
      container.exec_run(f'setsid bash -c \'unbuffer {cmd} > /proc/1/fd/1 2> /proc/1/fd/2\'')
    infra.connect_iface_ls(veth, switch_name, ip_cidr.split('/')[0], mac_addr)

    txn.put(f'container::{name}'.encode(), json.dumps(container_info).encode())


def get_containers_info():
  containers_info = []
  with database.db_env.begin() as txn:
    cursor = txn.cursor()
    prefix = b'container::'
    for key, value in cursor:
      if not key.startswith(prefix):
        continue
      name = key[len(prefix):].decode()
      container_info = json.loads(value.decode())
      containers_info.append((name, container_info))
  return containers_info


def clean_container():
  with database.db_env.begin(write=True) as txn:
    cursor = txn.cursor()
    prefix = b'container::'
    for key, value in cursor:
      if not key.startswith(prefix):
        continue
      name = key[len(prefix):].decode()
      container_info = json.loads(value.decode())

      infra.remove_ovs_bridge_port(container_info["veth"])
      try:
        container = client.containers.get(container_info['id'])
      except docker.errors.NotFound:
        misc.warning(f'[Docker] Skip Remove Container : {name}')
        txn.delete(key)
        continue
      container.kill()
      container.remove()
      txn.delete(key)
      misc.warning(f'[Docker] Remove Container : {name}')
