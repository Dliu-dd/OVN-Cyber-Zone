import datetime

from sqlalchemy import orm

from database import Packet


def store_packet(
  db: orm.Session,
  monitor_name: str, ts: datetime.datetime, proto: str,
  src: str, dst: str, src_port: int, dst_port: int,
  payload: bytes):

  db_packet = Packet(monitor_name=monitor_name, ts=ts, proto=proto,
                     src=src, dst=dst, src_port=src_port, dst_port=dst_port,
                     payload=payload)
  db.add(db_packet)
  db.commit()
  db.refresh(db_packet)
  return db_packet
