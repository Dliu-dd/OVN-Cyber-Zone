from scapy.all import sniff
from scapy.packet import Packet

from zone.utils import container
from visual import parse
from visual import store
from visual import database


def handle_packet(pkt: Packet):
  ts, proto, src, dst, src_port, dst_port, payload = parse.parse_packet(pkt)
  interface = getattr(pkt, 'sniffed_on', None)
  if interface is None:
    name = '???'
  else:
    name = interface_name_map[interface]

  db = database.session()
  try:
    store.store_packet(db, name, ts, proto, src, dst, src_port, dst_port, payload)
  finally:
    db.close()


interface_name_map = {}
for name, container_info in container.get_containers_info():
  interface_name_map[container_info['veth']] = name
sniff(iface=list(interface_name_map.keys()), prn=handle_packet, store=0, filter='ip and (tcp or udp)')
