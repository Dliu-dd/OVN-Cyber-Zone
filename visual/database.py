import datetime

import sqlalchemy
from sqlalchemy import orm


class Base(orm.DeclarativeBase):
  pass


class Packet(Base):
  __tablename__ = 'packets'

  id: orm.Mapped[int] = orm.mapped_column(primary_key=True)
  monitor_name: orm.Mapped[str]
  ts: orm.Mapped[datetime.datetime] = orm.mapped_column(
    sqlalchemy.DateTime(timezone=True))
  proto: orm.Mapped[str] = orm.mapped_column(sqlalchemy.String(3))
  src: orm.Mapped[str] = orm.mapped_column(sqlalchemy.String(15))
  dst: orm.Mapped[str] = orm.mapped_column(sqlalchemy.String(15))
  src_port: orm.Mapped[int]
  dst_port: orm.Mapped[int]
  payload: orm.Mapped[bytes]


db_url = 'postgresql://user:pass@127.0.0.1:5432/db'
engine = sqlalchemy.create_engine(db_url)
session = orm.sessionmaker(engine, autocommit=False, autoflush=False)


with engine.begin() as conn:
  Base.metadata.create_all(conn)
