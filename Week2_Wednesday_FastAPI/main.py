from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class EmployeeRequest(BaseModel):
    name: str
    age: int

class EmployeeResponse(BaseModel):
    id: int
    name: str
    age: int
    message: str

employees = [
    {"id": 1, "name": "Ravi", "age": 24},
    {"id": 2, "name": "Priya", "age": 25}
]
@app.get("/")
def home():
    return {"message": "Welcome to Employee Management API"}

@app.get("/employees")
def get_employees():
    return employees

@app.post("/employees", response_model=EmployeeResponse)
def add_employee(employee: EmployeeRequest):

    new_id = len(employees) + 1

    new_employee = {
        "id": new_id,
        "name": employee.name,
        "age": employee.age
    }

    employees.append(new_employee)

    return {
        "id": new_id,
        "name": employee.name,
        "age": employee.age,
        "message": "Employee added successfully"
    }
@app.get("/employees/{employee_id}")
def get_employee(employee_id: int):

    for employee in employees:
        if employee["id"] == employee_id:
            return employee

    return {"message": "Employee not found"}

@app.get("/search")
def search_employee(name: str):

    for employee in employees:
        if employee["name"].lower() == name.lower():
            return employee

    return {"message": "Employee not found"}