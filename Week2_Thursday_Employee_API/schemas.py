from pydantic import BaseModel, Field

class DepartmentRequest(BaseModel):
    name: str = Field(min_length=2, max_length=100)

class DepartmentResponse(BaseModel):
    id: int
    name: str
    model_config = {"from_attributes": True}

class EmployeeRequest(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    age: int = Field(ge=18)
    salary: float = Field(gt=0)
    department_id: int | None = None
class EmployeeUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=100)
    age: int | None = Field(default=None, ge=18)
    salary: float | None = Field(default=None, gt=0)
    department_id: int | None = None
class EmployeeResponse(BaseModel):
    id: int
    name: str
    age: int
    salary: float
    department_id: int | None
    is_active: bool
    model_config = {"from_attributes": True}
