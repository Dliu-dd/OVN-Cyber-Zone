import atexit

from docker_utils import *
from ovn_utils import *


def clean():
    clean_ovn()
    clean_docker()
atexit.register(clean)


def main():
    if not check_image('client:latest'):
        build_image('client:latest', '.', 'Dockerfile.client')

    create_router('intra-lr')
    create_switch('intra-sw')
    create_router_switch_port('intra-lr', 'intra-sw', '00:00:00:00:01:00', '192.168.0.254/24')
    create_container('client:latest', 'intra-dns', '00:00:00:00:02:01', '192.168.0.1/24', '192.168.0.254', 'intra-sw')
    create_container('client:latest', 'intra-web', '00:00:00:00:02:02', '192.168.0.2/24', '192.168.0.254', 'intra-sw')
    create_container('client:latest', 'intra-db', '00:00:00:00:02:03', '192.168.0.3/24', '192.168.0.254', 'intra-sw')
    create_container('client:latest', 'intra-mail', '00:00:00:00:02:04', '192.168.0.4/24', '192.168.0.254', 'intra-sw')
    create_container('client:latest', 'intra-client', '00:00:00:00:02:05', '192.168.0.5/24', '192.168.0.254', 'intra-sw')

    create_switch('dmz-sw')
    create_router_switch_port('intra-lr', 'dmz-sw', '00:00:00:01:01:00', '203.66.30.11/24')
    create_container('client:latest', 'dmz-dns', '00:00:00:01:02:01', '203.66.30.1/24', '203.66.30.254', 'dmz-sw')
    create_container('client:latest', 'dmz-auth', '00:00:00:01:02:02', '203.66.30.2/24', '203.66.30.254', 'dmz-sw')
    create_container('client:latest', 'dmz-web', '00:00:00:01:02:03', '203.66.30.3/24', '203.66.30.254', 'dmz-sw')

    create_router('inter-lr')
    create_router_switch_port('inter-lr', 'dmz-sw', '00:00:00:01:01:01', '203.66.30.254/24')

    create_switch('mid-dns-sw')
    create_router_switch_port('inter-lr', 'mid-dns-sw', '00:00:00:02:01:00', '1.1.1.254/24')
    create_container('client:latest', 'inter-dns', '00:00:00:02:02:01', '1.1.1.1/24', '1.1.1.254', 'mid-dns-sw')

    create_switch('mid-hackmd-sw')
    create_router_switch_port('inter-lr', 'mid-hackmd-sw', '00:00:00:03:01:00', '99.83.179.254/24')
    create_container('client:latest', 'hackmd', '00:00:00:03:02:01', '99.83.179.177/24', '99.83.179.254', 'mid-hackmd-sw')

    create_switch('mid-client-sw')
    create_router_switch_port('inter-lr', 'mid-client-sw', '00:00:00:04:01:00', '120.113.200.254/24')
    create_container('client:latest', 'inter-client', '00:00:00:04:02:01', '120.113.200.21/24', '120.113.200.254', 'mid-client-sw')

    create_switch('mid-hacker-sw')
    create_router_switch_port('inter-lr', 'mid-hacker-sw', '00:00:00:05:01:00', '120.113.100.254/24')
    create_container('client:latest', 'hacker', '00:00:00:05:02:01', '120.113.100.41/24', '120.113.100.254', 'mid-hacker-sw')

    add_router_route('intra-lr', '0.0.0.0/0', '203.66.30.254')
    add_router_route('inter-lr', '192.168.0.0/24', '203.66.30.11')

    input('Enter to Exit > ')


if __name__ == '__main__':
    main()
