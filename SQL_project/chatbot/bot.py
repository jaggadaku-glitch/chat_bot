import random
from fastapi import FastAPI
from sqlalchemy.orm import sessionmaker
from backend.db import db_engine
from backend.models import DealInfo

SessionMaker = sessionmaker(bind=db_engine)
bot = FastAPI()

@bot.get("/chat/{msg}")
def talk(msg: str):
    s = SessionMaker()
    if "alert" in msg.lower():
        c = s.query(DealInfo).filter(DealInfo.d_amt > 10000).count()
        return {"bot_reply": f"{c} high-risk records detected."}
    msgs = ["Hey there!", "Need help checking deals?", "Fraud scan active."]
    return {"bot_reply": random.choice(msgs)}
