from fastapi import FastAPI

from employees import router as employee_router
from departments import router as department_router
app = FastAPI(title="Employee Management API")

@app.get("/")
def home():
    return {"message": "Welcome to Employee Management API"}

app.include_router(employee_router)
app.include_router(department_router)
