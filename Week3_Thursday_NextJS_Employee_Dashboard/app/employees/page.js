import Link from "next/link";
import employees from "../data/employees";

export default function Employees() {
  return (
    <main className="container">
      <h1>Employees</h1>

      <p className="subtitle">View all registered employees.</p>

      <div className="employee-list">
        {employees.map((employee) => (
          <div className="employee-card" key={employee.id}>
            <div>
              <h3>{employee.name}</h3>
              <p>{employee.role}</p>
              <p>{employee.department}</p>
              <p className="status">{employee.status}</p>
            </div>

            <Link
              href={`/employees/${employee.id}`}
              className="button"
            >
              View Details
            </Link>
          </div>
        ))}
      </div>
    </main>
  );
}
