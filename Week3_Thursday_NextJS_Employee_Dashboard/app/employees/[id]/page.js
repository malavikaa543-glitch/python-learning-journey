import Link from "next/link";
import { notFound } from "next/navigation";
import employees from "../../data/employees";
import EmployeeActions from "../EmployeeActions";

export default async function EmployeeDetails({ params }) {
  const { id } = await params;

  const employee = employees.find(
    (item) => item.id === Number(id)
  );

  if (!employee) {
    notFound();
  }

  return (
    <main className="container">
      <h1>Employee Details</h1>

      <div className="details-card">
        <h2>{employee.name}</h2>
        <p><strong>ID:</strong> {employee.id}</p>
        <p><strong>Role:</strong> {employee.role}</p>
        <p><strong>Department:</strong> {employee.department}</p>
        <p><strong>Email:</strong> {employee.email}</p>
        <p><strong>Status:</strong> {employee.status}</p>

        <EmployeeActions employeeName={employee.name} />

        <Link href="/employees" className="back-link">
          Back to Employees
        </Link>
      </div>
    </main>
  );
}