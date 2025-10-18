import atexit

from docker_utils import *
from ovn_utils import *


def clean():
    clean_ovn()
    clean_docker()
atexit.register(clean)


def add_intra_acl(intra_sw_name: str):
    run_command(f'sudo ovn-nbctl acl-add {intra_sw_name} to-lport 3001 "ip4.src==192.168.0.0/24" allow-related')
    run_command(f'sudo ovn-nbctl acl-add {intra_sw_name} to-lport 3000 "ip4.dst==192.168.0.0/24" drop')


def main():
    if not check_image('ovn-zone/client:latest'):
        build_image('ovn-zone/client:latest', '.', 'Dockerfile.client')

    if not check_image('ovn-zone/intra-dns:latest'):
        build_image('ovn-zone/intra-dns:latest', './intra/dns')
    if not check_image('ovn-zone/intra-web:latest'):
        build_image('ovn-zone/intra-web:latest', './intra/web')
    if not check_image('ovn-zone/intra-db:latest'):
        build_image('ovn-zone/intra-db:latest', './intra/db')
    if not check_image('ovn-zone/intra-mail:latest'):
        build_image('ovn-zone/intra-mail:latest', './intra/mail')
    if not check_image('ovn-zone/intra-client:latest'):
        build_image('ovn-zone/intra-client:latest', './intra/client')
    if not check_image('ovn-zone/intra-hacker:latest'):
        build_image('ovn-zone/intra-hacker:latest', './intra/hacker')

    if not check_image('ovn-zone/dmz-dns:latest'):
        build_image('ovn-zone/dmz-dns:latest', './dmz/dns')
    if not check_image('ovn-zone/dmz-web:latest'):
        build_image('ovn-zone/dmz-web:latest', './dmz/web')
    if not check_image('ovn-zone/dmz-auth:latest'):
        build_image('ovn-zone/dmz-auth:latest', './dmz/auth')

    if not check_image('ovn-zone/inter-dns:latest'):
        build_image('ovn-zone/inter-dns:latest', './inter/dns')
    if not check_image('ovn-zone/inter-hackmd:latest'):
        build_image('ovn-zone/inter-hackmd:latest', './inter/hackmd')
    if not check_image('ovn-zone/inter-client:latest'):
        build_image('ovn-zone/inter-client:latest', './inter/client')

    create_router('intra-lr')
    create_switch('intra-sw')
    create_router_switch_port('intra-lr', 'intra-sw', '00:00:00:00:01:00', '192.168.0.254/24')
    create_container('ovn-zone/intra-dns:latest', 'intra-dns', '00:00:00:00:02:01', '192.168.0.1/24', '192.168.0.254', 'intra-sw', cmd='docker-entrypoint.sh')
    create_container('ovn-zone/intra-web:latest', 'intra-web', '00:00:00:00:02:02', '192.168.0.2/24', '192.168.0.254', 'intra-sw', cmd='/app/entrypoint.sh', dns=['192.168.0.1'], environment={'DB_HOST': 'db.project.com'})
    create_container('ovn-zone/intra-db:latest', 'intra-db', '00:00:00:00:02:03', '192.168.0.3/24', '192.168.0.254', 'intra-sw', dns=['192.168.0.1'], cmd='docker-entrypoint.sh mysqld', environment={'MYSQL_RANDOM_ROOT_PASSWORD': 'yes', 'MYSQL_USER': 'user', 'MYSQL_PASSWORD': 'user', 'MYSQL_DATABASE': 'database'})
    create_container('ovn-zone/intra-mail:latest', 'intra-mail', '00:00:00:00:02:04', '192.168.0.4/24', '192.168.0.254', 'intra-sw', dns=['192.168.0.1'], cmd='/entrypoint.sh')
    create_container('ovn-zone/intra-client:latest', 'intra-client', '00:00:00:00:02:05', '192.168.0.5/24', '192.168.0.254', 'intra-sw', dns=['192.168.0.1'], cmd='/etc/init.d/dbus start && /usr/sbin/xrdp-sesman && /usr/sbin/xrdp -nodaemon', connect_host=True)
    create_container('ovn-zone/intra-hacker:latest', 'intra-hacker', '00:00:00:00:02:06', '192.168.0.6/24', '192.168.0.254', 'intra-sw', dns=['192.168.0.1'])

    create_switch('dmz-sw')
    create_router_switch_port('intra-lr', 'dmz-sw', '00:00:00:01:01:00', '203.66.30.11/24')
    create_container('ovn-zone/dmz-dns:latest', 'dmz-dns', '00:00:00:01:02:01', '203.66.30.1/24', '203.66.30.254', 'dmz-sw', cmd='docker-entrypoint.sh')
    create_container('ovn-zone/dmz-auth:latest', 'dmz-auth', '00:00:00:01:02:02', '203.66.30.2/24', '203.66.30.254', 'dmz-sw', cmd='python3 server.py', connect_host=True)
    create_container('ovn-zone/dmz-web:latest', 'dmz-web', '00:00:00:01:02:03', '203.66.30.3/24', '203.66.30.254', 'dmz-sw', cmd='/docker-entrypoint.sh nginx -g "daemon off;"')

    create_router('inter-lr')
    create_router_switch_port('inter-lr', 'dmz-sw', '00:00:00:01:01:01', '203.66.30.254/24')

    create_switch('mid-dns-sw')
    create_router_switch_port('inter-lr', 'mid-dns-sw', '00:00:00:02:01:00', '1.1.1.254/24')
    create_container('ovn-zone/inter-dns:latest', 'inter-dns', '00:00:00:02:02:01', '1.1.1.1/24', '1.1.1.254', 'mid-dns-sw', cmd='docker-entrypoint.sh')

    create_switch('mid-hackmd-sw')
    create_router_switch_port('inter-lr', 'mid-hackmd-sw', '00:00:00:03:01:00', '99.83.179.254/24')
    create_container('ovn-zone/inter-hackmd:latest', 'hackmd', '00:00:00:03:02:01', '99.83.179.177/24', '99.83.179.254', 'mid-hackmd-sw', cmd='/docker-entrypoint.sh nginx -g "daemon off;"')

    create_switch('mid-client-sw')
    create_router_switch_port('inter-lr', 'mid-client-sw', '00:00:00:04:01:00', '120.113.200.254/24')
    create_container('ovn-zone/inter-client:latest', 'inter-client', '00:00:00:04:02:01', '120.113.200.21/24', '120.113.200.254', 'mid-client-sw')

    create_switch('mid-hacker-sw')
    create_router_switch_port('inter-lr', 'mid-hacker-sw', '00:00:00:05:01:00', '120.113.100.254/24')
    create_container('ovn-zone/client:latest', 'hacker', '00:00:00:05:02:01', '120.113.100.41/24', '120.113.100.254', 'mid-hacker-sw')

    add_router_route('intra-lr', '0.0.0.0/0', '203.66.30.254')
    add_router_route('inter-lr', '192.168.0.0/24', '203.66.30.11')

    add_intra_acl('intra-sw')
    success('OVN : Success create intranet ACL')

    input('Enter to Exit > ')


if __name__ == '__main__':
    main()
