from utils import *


ovn_router = []
ovn_switch = []


def clean_ovn():
    warning('OVN : Remove switches')
    for switch in ovn_switch:
        run_command(f'sudo ovn-nbctl ls-del {switch}')
        warning(f'    - {switch}')
    warning('OVN : Remove routers')
    for router in ovn_router:
        run_command(f'sudo ovn-nbctl lr-del {router}')
        warning(f'    - {router}')


def create_router(name: str):
    run_command(f'sudo ovn-nbctl lr-add {name}')
    ovn_router.append(name)
    success(f'OVN : Success create router - {name}')


def create_switch(name: str):
    run_command(f'sudo ovn-nbctl ls-add {name}')
    ovn_switch.append(name)
    success(f'OVN : Success create switch - {name}')


def create_router_switch_port(router_name: str, switch_name: str, mac_addr: str, ip_cidr: str):
    run_command(f'sudo ovn-nbctl lrp-add {router_name} {router_name}-{switch_name} {mac_addr} {ip_cidr}')
    run_command(f'sudo ovn-nbctl lsp-add {switch_name} {switch_name}-{router_name}')
    run_command(f'sudo ovn-nbctl lsp-set-type {switch_name}-{router_name} router')
    run_command(f'sudo ovn-nbctl lsp-set-addresses {switch_name}-{router_name} router')
    run_command(f'sudo ovn-nbctl lsp-set-options {switch_name}-{router_name} router-port={router_name}-{switch_name}')


def add_router_route(router_name: str, dest_cidr: str, next_hop: str):
    run_command(f'sudo ovn-nbctl lr-route-add {router_name} {dest_cidr} {next_hop}')
