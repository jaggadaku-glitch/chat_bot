from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, Integer, String, Float, TIMESTAMP, ForeignKey

Base = declarative_base()

class ClientInfo(Base):
    __tablename__ = 'client_data'
    cid = Column(Integer, primary_key=True)
    cname = Column(String)
    cemail = Column(String)
    cpass = Column(String)

class DealInfo(Base):
    __tablename__ = 'deal_log'
    did = Column(Integer, primary_key=True)
    cid = Column(Integer, ForeignKey('client_data.cid'))
    d_amt = Column(Float)
    d_mode = Column(String)
    d_flag = Column(String)
    made_on = Column(TIMESTAMP)
