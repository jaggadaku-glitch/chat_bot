import os
from dotenv import load_dotenv
from sqlalchemy import create_engine

load_dotenv()
usr = os.getenv("DB_USERNAME")
pwd = os.getenv("DB_PASSWORD")
nm = os.getenv("DB_TITLE")
host = os.getenv("DB_SERVER")
prt = os.getenv("DB_PORT")

conn_url = f"postgresql://{usr}:{pwd}@{host}:{prt}/{nm}"
db_engine = create_engine(conn_url)
