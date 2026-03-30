from sqlalchemy import create_engine, String, Integer, select
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = 'sqlite:///./app.db'

engine = create_engine(DATABASE_URL, connect_args = {'check_same_thread' : False})

sessionlocal = sessionmaker(bind = engine, autoflush = False, autocommit = False)

Base = declarative_base()

def get_db():
    db = sessionlocal()
    try:
        yield db
    finally:
        db.close()
