from zone import database
from zone.utils import misc


def connect_iface_ls(iface: str, ls: str, ip_addr: str, mac_addr: str):
  misc.run_shell_cmd(f'sudo ovn-nbctl lsp-add {ls} {iface}-port')
  misc.run_shell_cmd(f'sudo ovn-nbctl lsp-set-addresses {iface}-port "{mac_addr} {ip_addr}"')
  misc.run_shell_cmd(f'sudo ovs-vsctl add-port br-int {iface} -- set Interface {iface} external-ids:iface-id={iface}-port')


def remove_ovs_bridge_port(name: str):
  misc.run_shell_cmd(f'sudo ovs-vsctl del-port br-int {name}')


def create_lr(name: str):
  with database.db_env.begin(write=True) as txn:
    if txn.get(f'infra::lr::{name}'.encode()) is not None:
      misc.warning(f'[OVN] Skip OVN Router Create : {name}')
      return
    misc.run_shell_cmd(f'sudo ovn-nbctl lr-add {name}')
    txn.put(f'infra::lr::{name}'.encode(), b'1')
    misc.success(f'[OVN] Create OVN Router : {name}')


def create_ls(name: str):
  with database.db_env.begin(write=True) as txn:
    if txn.get(f'infra::ls::{name}'.encode()) is not None:
      misc.warning(f'[OVN] Skip OVN Switch Create : {name}')
      return
    misc.run_shell_cmd(f'sudo ovn-nbctl ls-add {name}')
    txn.put(f'infra::ls::{name}'.encode(), b'1')
    misc.success(f'[OVN] Create OVN Switch : {name}')


def connect_lr_ls(lr: str, ls: str, ip_cidr: str, mac_addr: str):
  misc.run_shell_cmd(f'sudo ovn-nbctl lrp-add {lr} {lr}-{ls} {mac_addr} {ip_cidr}')
  misc.run_shell_cmd(f'sudo ovn-nbctl lsp-add {ls} {ls}-{lr}')
  misc.run_shell_cmd(f'sudo ovn-nbctl lsp-set-type {ls}-{lr} router')
  misc.run_shell_cmd(f'sudo ovn-nbctl lsp-set-addresses {ls}-{lr} router')
  misc.run_shell_cmd(f'sudo ovn-nbctl lsp-set-options {ls}-{lr} router-port={lr}-{ls}')


def add_lr_route(lr: str, dest_cidr: str, next_hop: str):
  misc.run_shell_cmd(f'sudo ovn-nbctl lr-route-add {lr} {dest_cidr} {next_hop}')
  misc.success(f'[OVN] Add Router Route : {lr} {dest_cidr} via {next_hop}')


def add_ls_acl(ls: str, priority: int, match: str, action: str):
  misc.run_shell_cmd(f'sudo ovn-nbctl acl-add {ls} to-lport {priority} "{match}" {action}')
  misc.success(f'[OVN] Add Switch ACL : {ls} {priority} {match} {action}')


def clean_infra():
  with database.db_env.begin(write=True) as txn:
    cursor = txn.cursor()
    prefix_lr = b'infra::lr::'
    prefix_ls = b'infra::ls::'
    for key, _ in cursor:
      if key.startswith(prefix_lr):
        name = key[len(prefix_lr):].decode()
        misc.run_shell_cmd(f'sudo ovn-nbctl lr-del {name}')
        misc.warning(f'[OVN] Remove OVN Router : {name}')
        txn.delete(key)
        continue

      if key.startswith(prefix_ls):
        name = key[len(prefix_ls):].decode()
        misc.run_shell_cmd(f'sudo ovn-nbctl ls-del {name}')
        misc.warning(f'[OVN] Remove OVN Switch : {name}')
        txn.delete(key)
        continue
