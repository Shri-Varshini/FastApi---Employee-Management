from typing import Optional
from sqlmodel import Column, String, Integer
from app.database import Base

class Department(Base):
    __tablename__ = 'Department'
    id = Column(Integer, index=True, primary_key=True)
    name = Column(String, index = True)

