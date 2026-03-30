from pydantic import Field, BaseModel
from typing import Optional

class DepartmentBase(BaseModel):
    name : str

class CreateDepartment(DepartmentBase):
    pass

class ReadDepartment(DepartmentBase):
    id : int


