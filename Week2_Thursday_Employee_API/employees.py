from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import select

from database import get_db
from models import Employee, Department
from schemas import EmployeeRequest, EmployeeUpdate, EmployeeResponse


router = APIRouter(
    prefix="/employees",
    tags=["Employees"]
)

@router.get("/", response_model=list[EmployeeResponse])
def get_employees(
    department_id: int | None = None,
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, gt=0, le=100),
    db: Session = Depends(get_db)
):
    statement = select(Employee)

    if department_id is not None:
        statement = statement.where(
            Employee.department_id == department_id
        )

    employees = db.scalars(
        statement.offset(skip).limit(limit)
    ).all()

    return employees

@router.post("/", response_model=EmployeeResponse, status_code=201)
def create_employee(
    data: EmployeeRequest,
    db: Session = Depends(get_db)
):
    if data.department_id is not None:
        department = db.get(Department, data.department_id)

        if department is None:
            raise HTTPException(404, "Department not found")

    employee = Employee(**data.model_dump())

    try:
        db.add(employee)
        db.commit()
        db.refresh(employee)
        return employee

    except Exception:
        db.rollback()
        raise HTTPException(400, "Could not create employee")

@router.get("/{employee_id}", response_model=EmployeeResponse)
def get_employee(
    employee_id: int,
    db: Session = Depends(get_db)
):
    employee = db.get(Employee, employee_id)

    if employee is None:
        raise HTTPException(404, "Employee not found")

    return employee

@router.patch("/{employee_id}", response_model=EmployeeResponse)
def update_employee(
    employee_id: int,
    data: EmployeeUpdate,
    db: Session = Depends(get_db)
):
    employee = db.get(Employee, employee_id)

    if employee is None:
        raise HTTPException(404, "Employee not found")

    updates = data.model_dump(exclude_unset=True)

    if not updates:
        raise HTTPException(400, "No update data provided")

    for field in ("name", "age", "salary"):
        if field in updates and updates[field] is None:
            raise HTTPException(422, f"{field} cannot be null")

    if "department_id" in updates and updates["department_id"] is not None:
        department = db.get(Department, updates["department_id"])

        if department is None:
            raise HTTPException(404, "Department not found")

    for key, value in updates.items():
        setattr(employee, key, value)

    try:
        db.commit()
        db.refresh(employee)
        return employee

    except Exception:
        db.rollback()
        raise HTTPException(400, "Could not update employee")

@router.delete("/{employee_id}", status_code=204)
def delete_employee(
    employee_id: int,
    db: Session = Depends(get_db)
):
    employee = db.get(Employee, employee_id)

    if employee is None:
        raise HTTPException(404, "Employee not found")

    employee.is_active = False

    db.commit()

    return None
