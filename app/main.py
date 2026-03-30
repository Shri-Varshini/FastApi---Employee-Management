from fastapi import FastAPI
from model.employee import Employee

from routes import employee, department
from database import Base, engine

app = FastAPI()

@app.get('/')
async def root():
    return {'message' : 'Hello World'}


Base.metadata.create_all(bind=engine)

app.include_router(employee.router)
app.include_router(department.router)

# @app.post('/Create_Employees')
# def create_employee(emp : Employee):
#     return {'message' : f'Employee {emp.name} created', 'data' : emp.dict()}
