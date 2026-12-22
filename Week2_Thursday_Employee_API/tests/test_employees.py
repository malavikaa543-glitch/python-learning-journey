def test_create_employee(client):
    response = client.post(
        "/employees/",
        json={
            "name": "Test Employee",
            "age": 25,
            "salary": 30000,
            "department_id": None
        }
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Test Employee"
    assert response.json()["age"] == 25
    assert response.json()["salary"] == 30000
    assert response.json()["department_id"] is None


def test_get_employees(client):
    response = client.get("/employees/")

    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_create_employee_invalid_age(client):
    response = client.post(
        "/employees/",
        json={
            "name": "Invalid Employee",
            "age": 15,
            "salary": 30000,
            "department_id": None
        }
    )

    assert response.status_code == 422

def test_get_employee_not_found(client):
    response = client.get("/employees/99999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Employee not found"
def test_filter_employees_by_department(client):
    department_response = client.post(
        "/departments/",
        json={"name": "Testing IT"}
    )

    assert department_response.status_code == 201

    department_id = department_response.json()["id"]

    employee_response = client.post(
        "/employees/",
        json={
            "name": "IT Employee",
            "age": 24,
            "salary": 35000,
            "department_id": department_id
        }
    )

    assert employee_response.status_code == 201

    response = client.get(
        f"/employees/?department_id={department_id}"
    )

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["name"] == "IT Employee"
    assert response.json()[0]["department_id"] == department_id

def test_create_department(client):
    response = client.post(
        "/departments/",
        json={"name": "IT"}
    )

    assert response.status_code == 201
    assert response.json()["name"] == "IT"