from sqlalchemy import Column, Integer, String, ForeignKey, Date
from app.database import Base

class Employee(Base):
    __tablename__ = 'Employee'
    id = Column(Integer, primary_key = True, index = True)
    name = Column(String, index = True)
    email = Column(String,  index = True, unique = True, nullable = True)
    dept_id = Column(Integer, ForeignKey("Department.id"), nullable=False)
    dateofjoining = Column(Date, index = True)
    phone_number = Column(String, nullable=True)