import atexit

from zone.utils import misc
from zone.utils import container
from zone.utils import network
from zone.utils import infra


def main():
  def clean():
    container.clean_container()
    network.clean_networks()
    infra.clean_infra()
  atexit.register(clean)

  infra.create_lr('intra-lr')
  infra.create_ls('intra-sw')
  infra.connect_lr_ls('intra-lr', 'intra-sw', '192.168.0.254/24', '00:00:00:00:01:00')
  container.create_container(
    'ovn-cyber-zone/intra-dns', 'intra-dns', '00:00:00:00:02:01',
    '192.168.0.1/24', '192.168.0.254', 'intra-sw', cmd='docker-entrypoint.sh')
  container.create_container(
    'ovn-cyber-zone/intra-web', 'intra-web', '00:00:00:00:02:02',
    '192.168.0.2/24', '192.168.0.254', 'intra-sw', cmd='/app/entrypoint.sh', dns=['192.168.0.1'], environment={'DB_HOST': 'db.project.com'})
  container.create_container(
    'ovn-cyber-zone/intra-db', 'intra-db', '00:00:00:00:02:03',
    '192.168.0.3/24', '192.168.0.254', 'intra-sw', dns=['192.168.0.1'], cmd='docker-entrypoint.sh mysqld',
    environment={'MYSQL_RANDOM_ROOT_PASSWORD': 'yes', 'MYSQL_USER': 'user', 'MYSQL_PASSWORD': 'user', 'MYSQL_DATABASE': 'database'})
  container.create_container(
    'ovn-cyber-zone/intra-mail', 'intra-mail', '00:00:00:00:02:04',
    '192.168.0.4/24', '192.168.0.254', 'intra-sw', dns=['192.168.0.1'], cmd='/entrypoint.sh')
  container.create_container(
    'ovn-cyber-zone/intra-client', 'intra-client', '00:00:00:00:02:05',
    '192.168.0.5/24', '192.168.0.254', 'intra-sw', dns=['192.168.0.1'], cmd='/entrypoint.sh', export=True)
  container.create_container(
    'ovn-cyber-zone/intra-hacker', 'intra-hacker', '00:00:00:00:02:06',
    '192.168.0.6/24', '192.168.0.254', 'intra-sw', dns=['192.168.0.1'])

  infra.create_ls('dmz-sw')
  infra.connect_lr_ls('intra-lr', 'dmz-sw', '203.66.30.11/24', '00:00:00:01:01:00')
  container.create_container(
    'ovn-cyber-zone/dmz-dns', 'dmz-dns', '00:00:00:01:02:01',
    '203.66.30.1/24', '203.66.30.254', 'dmz-sw', cmd='docker-entrypoint.sh')
  container.create_container(
    'ovn-cyber-zone/dmz-auth', 'dmz-auth', '00:00:00:01:02:02',
    '203.66.30.2/24', '203.66.30.254', 'dmz-sw', cmd='python3 server.py', export=True)
  container.create_container(
    'ovn-cyber-zone/dmz-web', 'dmz-web', '00:00:00:01:02:03',
    '203.66.30.3/24', '203.66.30.254', 'dmz-sw', cmd='/docker-entrypoint.sh nginx -g "daemon off;"')

  infra.create_lr('inter-lr')
  infra.connect_lr_ls('inter-lr', 'dmz-sw', '203.66.30.254/24', '00:00:00:01:01:01')

  infra.create_ls('mid-dns-sw')
  infra.connect_lr_ls('inter-lr', 'mid-dns-sw', '1.1.1.254/24', '00:00:00:02:01:00')
  container.create_container(
    'ovn-cyber-zone/inter-dns', 'inter-dns', '00:00:00:02:02:01',
    '1.1.1.1/24', '1.1.1.254', 'mid-dns-sw', cmd='docker-entrypoint.sh')

  infra.create_ls('mid-hackmd-sw')
  infra.connect_lr_ls('inter-lr', 'mid-hackmd-sw', '99.83.179.254/24', '00:00:00:03:01:00')
  container.create_container(
    'ovn-cyber-zone/inter-hackmd', 'hackmd', '00:00:00:03:02:01',
    '99.83.179.177/24', '99.83.179.254', 'mid-hackmd-sw', cmd='/docker-entrypoint.sh nginx -g "daemon off;"')

  infra.create_ls('mid-client-sw')
  infra.connect_lr_ls('inter-lr', 'mid-client-sw', '120.113.200.254/24', '00:00:00:04:01:00')
  container.create_container(
    'ovn-cyber-zone/inter-client-1', 'inter-client-1', '00:00:00:04:02:01',
    '120.113.200.21/24', '120.113.200.254', 'mid-client-sw')
  container.create_container(
    'ovn-cyber-zone/inter-client-2', 'inter-client-2', '00:00:00:04:02:02',
    '120.113.200.22/24', '120.113.200.254', 'mid-client-sw')

  infra.create_ls('mid-hacker-sw')
  infra.connect_lr_ls('inter-lr', 'mid-hacker-sw', '120.113.100.254/24', '00:00:00:05:01:00')
  container.create_container(
    'ovn-cyber-zone/intra-hacker', 'hacker', '00:00:00:05:02:01',
    '120.113.100.41/24', '120.113.100.254', 'mid-hacker-sw')

  infra.add_lr_route('intra-lr', '0.0.0.0/0', '203.66.30.254')
  infra.add_lr_route('inter-lr', '192.168.0.0/24', '203.66.30.11')

  infra.add_ls_acl('intra-sw', 3000, 'ip4.dst==192.168.0.0/24', 'drop')
  infra.add_ls_acl('intra-sw', 3010, 'ip4.src==192.168.0.0/24', 'allow-related')


  try:
    input('Enter to Exit > ')
  except Exception:
    misc.logging_new_line()
  except KeyboardInterrupt:
    misc.logging_new_line()


if __name__ == '__main__':
  main()
