from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
import os

#db_url = "postgresql://postgres:MahesvaraBS23@localhost:5432/fastapi"
db_url = os.getenv("db_url", "postgresql://postgres:MahesvaraBS23@db:5432/fastapi")
engine = create_engine(db_url)
session = sessionmaker(autocommit = False, autoflush = False, bind = engine)