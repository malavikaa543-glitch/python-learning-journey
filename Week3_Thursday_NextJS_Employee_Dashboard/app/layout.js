import "./globals.css";
import Link from "next/link";

export const metadata = {
  title: "Employee Management System",
  description: "Employee Dashboard built using Next.js",
};

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body>
        <header className="header">
          <h2>Employee Management</h2>

          <nav>
            <Link href="/">Dashboard</Link>
            <Link href="/employees">Employees</Link>
          </nav>
        </header>

        {children}

        <footer>
          <p>Employee Management System</p>
        </footer>
      </body>
    </html>
  );
}
