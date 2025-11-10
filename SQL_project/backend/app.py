from fastapi import FastAPI
from sqlalchemy.orm import sessionmaker
from db import db_engine
from models import DealInfo

SessionLocal = sessionmaker(bind=db_engine)
app = FastAPI()

@app.get("/deals")
def get_all():
    s = SessionLocal()
    data = s.query(DealInfo).all()
    return [{"did": d.did, "amt": d.d_amt, "mode": d.d_mode, "flag": d.d_flag} for d in data]

@app.get("/risk")
def get_risky():
    s = SessionLocal()
    flagged = s.query(DealInfo).filter(DealInfo.d_amt > 10000).count()
    return {"alert_count": flagged}
