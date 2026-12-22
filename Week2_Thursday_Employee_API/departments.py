from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select
from database import get_db
from models import Department, Employee
from schemas import DepartmentRequest, DepartmentResponse

router = APIRouter(prefix="/departments", tags=["Departments"])

@router.post("/", response_model=DepartmentResponse, status_code=201)
def create_department(
    data: DepartmentRequest,
    db: Session = Depends(get_db)
):
    department = Department(name=data.name)

    try:
        db.add(department)
        db.commit()
        db.refresh(department)
        return department

    except Exception:
        db.rollback()
        raise HTTPException(400, "Could not create department")

@router.get("/", response_model=list[DepartmentResponse])
def get_departments(db: Session = Depends(get_db)):
    departments = db.scalars(select(Department)).all()
    return departments
@router.get("/{department_id}", response_model=DepartmentResponse)
def get_department(
    department_id: int,
    db: Session = Depends(get_db)
):
    department = db.get(Department, department_id)

    if department is None:
        raise HTTPException(404, "Department not found")

    return department

@router.put("/{department_id}", response_model=DepartmentResponse)
def update_department(
    department_id: int,
    data: DepartmentRequest,
    db: Session = Depends(get_db)
):
    department = db.get(Department, department_id)

    if department is None:
        raise HTTPException(404, "Department not found")

    department.name = data.name

    try:
        db.commit()
        db.refresh(department)
        return department

    except Exception:
        db.rollback()
        raise HTTPException(400, "Could not update department")

@router.delete("/{department_id}")
def delete_department(
    department_id: int,
    db: Session = Depends(get_db)
):
    department = db.get(Department, department_id)

    if department is None:
        raise HTTPException(404, "Department not found")

    employees = db.scalars(
        select(Employee).where(
            Employee.department_id == department_id
        )
    ).all()

    if employees:
        raise HTTPException(
            409,
            "Remove or reassign employees before deleting this department"
        )

    db.delete(department)
    db.commit()

    return {"message": "Department deleted successfully"}
