let employees = [
    { id: 1, name: "Arun", age: 22, salary: 30000, department: "IT" },
    { id: 2, name: "Priya", age: 24, salary: 35000, department: "HR" },
    { id: 3, name: "David", age: 25, salary: 40000, department: "Finance" }
];

const form = document.getElementById("employeeForm");
const table = document.getElementById("employeeTable");
const search = document.getElementById("searchInput");
const count = document.getElementById("employeeCount");
const emptyMessage = document.getElementById("emptyMessage");

function displayEmployees(list) {
    table.innerHTML = "";

    count.textContent = "Total Employees: " + employees.length;

    if (list.length === 0) {
        emptyMessage.style.display = "block";
    } else {
        emptyMessage.style.display = "none";
    }

    list.forEach(employee => {
        const row = document.createElement("tr");

        row.innerHTML = `
            <td>${employee.id}</td>
            <td>${employee.name}</td>
            <td>${employee.age}</td>
            <td>${employee.salary}</td>
            <td>${employee.department}</td>
            <td>
                <button class="view-btn" onclick="viewEmployee(${employee.id})">
                    View
                </button>

                <button class="delete-btn" onclick="deleteEmployee(${employee.id})">
                    Delete
                </button>
            </td>
        `;

        table.appendChild(row);
    });
}

form.addEventListener("submit", function(event) {
    event.preventDefault();

    const newEmployee = {
        id: employees.length > 0
            ? Math.max(...employees.map(employee => employee.id)) + 1
            : 1,

        name: document.getElementById("name").value.trim(),
        age: Number(document.getElementById("age").value),
        salary: Number(document.getElementById("salary").value),
        department: document.getElementById("department").value.trim()
    };

    if (newEmployee.age < 18 || newEmployee.salary < 0 ||
        !newEmployee.name || !newEmployee.department) {
        alert("Please enter valid employee details.");
        return;
    }

    employees.push(newEmployee);

    displayEmployees(employees);
    form.reset();

    alert("Employee added successfully!");
});

function deleteEmployee(id) {
    if (confirm("Do you want to delete this employee?")) {
        employees = employees.filter(employee => employee.id !== id);

        displayEmployees(employees);

        document.getElementById("detailsContainer").style.display = "none";
    }
}

search.addEventListener("input", () => {
    const value = search.value.toLowerCase();

    const result = employees.filter(employee =>
        employee.name.toLowerCase().includes(value) ||
        employee.department.toLowerCase().includes(value)
    );

    displayEmployees(result);
});

function viewEmployee(id) {
    const employee = employees.find(employee => employee.id === id);

    if (employee) {
        document.getElementById("detailsContainer").style.display = "block";

        document.getElementById("employeeDetails").innerHTML = `
            <p>ID: ${employee.id}</p>
            <p>Name: ${employee.name}</p>
            <p>Age: ${employee.age}</p>
            <p>Salary: ₹${employee.salary}</p>
            <p>Department: ${employee.department}</p>
        `;
    }
}

function loadMessage() {
    return new Promise(resolve => {
        resolve("Employee application is ready!");
    });
}

async function showMessage() {
    const message = await loadMessage();
    console.log(message);
}

showMessage();

const employeeJSON = JSON.stringify(employees);

const employeeData = JSON.parse(employeeJSON);

console.log(employeeData);

displayEmployees(employees);
