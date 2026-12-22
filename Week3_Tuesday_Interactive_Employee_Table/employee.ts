interface Employee {
    id: number;
    name: string;
    age: number;
    department: string;
    salary: number;
}

let employeeList: Employee[] = [
    { id: 1, name: "Arun", age: 22, department: "IT", salary: 30000 },
    { id: 2, name: "Priya", age: 23, department: "HR", salary: 35000 },
    { id: 3, name: "David", age: 24, department: "Finance", salary: 32000 }
];

function showEmployees() {
    console.log(employeeList);
}
function addEmployee(employee: Employee) {
    employeeList.push(employee);
}

function searchEmployee(name: string) {
    return employeeList.find(emp => emp.name === name);
}

function deleteEmployee(id: number) {
    employeeList = employeeList.filter(emp => emp.id !== id);
}
async function getEmployees() {
    return employeeList;
}

let employeeData = JSON.stringify(employeeList);

showEmployees();

addEmployee({
    id: 4,
    name: "Meena",
    age: 22,
    department: "IT",
    salary: 28000
});

console.log(searchEmployee("Priya"));

deleteEmployee(3);

getEmployees().then(data => console.log(data));

console.log(employeeData);
export {};
