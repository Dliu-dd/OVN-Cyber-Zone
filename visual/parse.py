import datetime

from scapy.all import IP, TCP, UDP
from scapy.packet import Packet


def parse_packet(pkt: Packet):
  ts = datetime.datetime.fromtimestamp(float(pkt.time), tz=datetime.timezone.utc)

  if not pkt.haslayer(IP):
    return
  ip = pkt[IP]
  src, dst = ip.src, ip.dst

  proto = None
  src_port, dst_port = None, None
  payload = b''

  if pkt.haslayer(TCP):
    proto = 'TCP'
    tcp = pkt[TCP]
    src_port = tcp.sport
    dst_port = tcp.dport
    payload = bytes(tcp.payload)
  elif pkt.haslayer(UDP):
    proto = 'UDP'
    udp = pkt[UDP]
    src_port = udp.sport
    dst_port = udp.dport
    payload = bytes(udp.payload)
  else:
    return
  
  return ts, proto, src, dst, src_port, dst_port, payload
