from pydantic import Field, BaseModel, EmailStr
from typing import Optional
from datetime import date

class EmployeeBase(BaseModel):
    name : str = Field(..., description = 'Employee Name')
    email : EmailStr = Field(..., description = 'Employee Email')
    dept_id : int = Field(..., gt = 0, description = 'Department ID')
    dateofjoining : date = Field(..., description='Date of joining')
    
class CreateEmployee(EmployeeBase):
    pass

class ReadEmployee(EmployeeBase):
    name : str
    email : EmailStr
    dept_id : int
    dateofjoining : date

class UpdateEmployee(BaseModel):
    name : Optional[str] = None
    email : Optional[EmailStr] = Field(None, description = 'Employee Email')
    dept_id : Optional[int] = Field(None, description = 'Department ID')
    dateofjoining : Optional[date] = None
