import React, { useState } from "react";
import "./App.css";

function Employee(props) {
    return (
        <div className="employee">
            <h3>{props.name}</h3>
            <p>Department: {props.department}</p>

            <button onClick={props.deleteEmployee}>
                Delete
            </button>
        </div>
    );
}
function App() {
    const [employees, setEmployees] = useState([
        { id: 1, name: "Arun", department: "IT" },
        { id: 2, name: "Priya", department: "HR" },
        { id: 3, name: "David", department: "Finance" }
    ]);

    const [name, setName] = useState("");
    const [department, setDepartment] = useState("");

    function addEmployee(event) {
        event.preventDefault();

        if (name === "" || department === "") {
            alert("Please fill all fields");
            return;
        }

        const newEmployee = {
            id: Date.now(),
            name: name,
            department: department
        };

        setEmployees([...employees, newEmployee]);

        setName("");
        setDepartment("");
    }
    function deleteEmployee(id) {
        setEmployees(
            employees.filter(emp => emp.id !== id)
        );
    }

    return (
        <div className="container">

            <h1>Employee Management</h1>

            {/* Employee form */}
            <form onSubmit={addEmployee}>

                <input
                    type="text"
                    placeholder="Employee Name"
                    value={name}
                    onChange={(e) => setName(e.target.value)}
                />

                <input
                    type="text"
                    placeholder="Department"
                    value={department}
                    onChange={(e) => setDepartment(e.target.value)}
                />

                <button type="submit">
                    Add Employee
                </button>

            </form>

            <h2>Employee List</h2>

            {/* Display employees */}
            {employees.map(emp => (
                <Employee
                    key={emp.id}
                    name={emp.name}
                    department={emp.department}
                    deleteEmployee={() => deleteEmployee(emp.id)}
                />
            ))}

        </div>
    );
}

export default App;
