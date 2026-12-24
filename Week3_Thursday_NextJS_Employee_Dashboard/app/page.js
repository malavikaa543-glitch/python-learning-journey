import Link from "next/link";
import employees from "./data/employees";

export default function Home() {
  const totalEmployees = employees.length;

  const activeEmployees = employees.filter(
    (employee) => employee.status === "Active"
  ).length;

  const departments = [
    ...new Set(employees.map((employee) => employee.department)),
  ];

  return (
    <main className="container">
      <h1>Employee Dashboard</h1>

      <p className="subtitle">
        Welcome to the Employee Management System!
      </p>

      <div className="dashboard-cards">
        <div className="card">
          <h3>Total Employees</h3>
          <p className="number">{totalEmployees}</p>
        </div>

        <div className="card">
          <h3>Active Employees</h3>
          <p className="number">{activeEmployees}</p>
        </div>

        <div className="card">
          <h3>Departments</h3>
          <p className="number">{departments.length}</p>
        </div>
      </div>

      <Link href="/employees" className="button">
        View Employees
      </Link>
    </main>
  );
}
