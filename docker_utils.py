import uuid

import docker
import docker.errors
from docker.models.networks import Network
from docker.models.containers import Container

from utils import *


temp_network: str | None = None
forward_network: str | None = None
networks: list[Network] = []
containers: list[Container] = []
client = docker.from_env()


def check_image(name: str):
    try:
        client.images.get(name)
    except docker.errors.ImageNotFound:
        return False
    return True


def build_image(name: str, path: str, filename: str = 'Dockerfile'):
    info(f'Docker : Build image - {name}')
    client.images.build(path=path, tag=name, rm=True, dockerfile=filename)
    success(f'Docker : Success build image')


def get_temp_network_id():
    global temp_network

    if temp_network is None:
        temp_network = uuid.uuid4().hex
        return create_network(temp_network).short_id
    else:
        return client.networks.get(temp_network).short_id


def get_forward_network_id():
    global forward_network

    if forward_network is None:
        forward_network = uuid.uuid4().hex
        return create_network(forward_network).short_id
    else:
        return client.networks.get(forward_network).short_id


def create_network(name: str):
    network = client.networks.create(name, driver='bridge')
    networks.append(network)
    success(f'Docker : Create network - {name}')
    return network


def create_container(image: str, name: str, mac: str, ip_cidr: str, gateway: str, switch_name: str,
        cmd: str | None = None, dns: list[str] = ['1.1.1.1'], environment: dict[str, str] | None = None, connect_host: bool = False):
    temp_network_id = get_temp_network_id()

    container = client.containers.run(image, name=name, mac_address=mac, cap_add=['NET_ADMIN', 'NET_RAW'], network=temp_network, detach=True, environment=environment, dns=dns)
    if connect_host:
        forward_network_id = get_forward_network_id()
        client.networks.get(forward_network).connect(container)
    containers.append(container)
    success(f'Docker : Create container - {name}')

    veth = run_command(f"ip addr | grep 'master br-{temp_network_id}'").split()[1].split(b'@')[0].decode()
    run_command(f'sudo ip link set {veth} nomaster')
    info(f'    "{name}" Interface : {veth}')
    container.exec_run(f'ip addr flush eth0')
    container.exec_run(f'ip addr add {ip_cidr} dev eth0')
    container.exec_run('ip route del default')
    container.exec_run(f'ip route add default via {gateway}')
    if cmd is not None:
        container.exec_run(f'setsid bash -c \'unbuffer {cmd} > /proc/1/fd/1 2> /proc/1/fd/2\'')

    run_command(f'sudo ovn-nbctl lsp-add {switch_name} {name}-port')
    run_command(f'sudo ovn-nbctl lsp-set-addresses {name}-port "{mac} {ip_cidr.split("/")[0]}"')
    run_command(f'sudo ovs-vsctl add-port br-int {veth} -- set Interface {veth} external-ids:iface-id={name}-port')


def clean_docker():
    global temp_network

    warning('Docker : Stop & Remove containers')
    for container in containers:
        container.kill()
        container.remove()
    warning('Docker : Remove networks')
    temp_network = None
    for network in networks:
        network.remove()
