from sqlalchemy import Column, Integer, String, Double, DateTime, BLOB, ForeignKey
from database import Base

class DBMaps(Base):
    __tablename__ = "maps"
    id = Column(Integer, primary_key=True)
    width = Column(Integer)
    height = Column(Integer)
    resolution = Column(Double)
    source_name = Column(String)
    creation_time = Column(DateTime)
    name = Column(String)
    frame = Column(String)
    data = Column(BLOB)

class DBIOriginalPosition(Base):
    __tablename__ = "original_positions"
    id = Column(Integer, primary_key=True)
    x = Column(Double)
    y = Column(Double)
    yaw = Column(Double)
    map_id = Column(Integer, ForeignKey("maps.id"))