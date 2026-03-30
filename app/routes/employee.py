from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from model.employee import Employee
from model.department import Department
from schema.employee import CreateEmployee, ReadEmployee, UpdateEmployee

router = APIRouter(prefix="/employees", tags=["Employees"])

@router.post("/", response_model=ReadEmployee)
def create_employee(emp: CreateEmployee, db: Session = Depends(get_db)):

    dept = db.query(Department).filter(Department.id == emp.dept_id).first()
    if not dept:
        raise HTTPException(status_code=404, detail="Department not found")

    new_emp = Employee(
        name=emp.name,
        email=emp.email,
        dept_id=emp.dept_id,
        dateofjoining=emp.dateofjoining
    )
    db.add(new_emp)
    db.commit()
    db.refresh(new_emp)
    return new_emp

@router.get("/", response_model=list[ReadEmployee])
def get_employees(db: Session = Depends(get_db)):
    return db.query(Employee).all()

@router.get("/{emp_id}", response_model=ReadEmployee)
def get_employee(emp_id: int, db: Session = Depends(get_db)):
    emp = db.query(Employee).filter(Employee.id == emp_id).first()
    if not emp:
        raise HTTPException(status_code=404, detail="Employee not found")
    return emp

@router.patch("/{emp_id}", response_model=ReadEmployee)
def update_employee(emp_id: int, emp_data: UpdateEmployee, db: Session = Depends(get_db)):
    emp = db.query(Employee).filter(Employee.id == emp_id).first()
    if not emp:
        raise HTTPException(status_code=404, detail="Employee not found")

    update_data = emp_data.dict(exclude_unset=True)

    if "dept_id" in update_data:
        dept = db.query(Department).filter(Department.id == update_data["dept_id"]).first()
        if not dept:
            raise HTTPException(status_code=404, detail="Department not found")

    for key, value in update_data.items():
        setattr(emp, key, value)

    db.commit()
    db.refresh(emp)
    return emp

@router.delete("/{emp_id}")
def delete_employee(emp_id: int, db: Session = Depends(get_db)):
    emp = db.query(Employee).filter(Employee.id == emp_id).first()
    if not emp:
        raise HTTPException(status_code=404, detail="Employee not found")
    
    db.delete(emp)
    db.commit()
    return {"message": "Employee deleted successfully"}