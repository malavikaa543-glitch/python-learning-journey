"use client";

import { useState } from "react";

export default function EmployeeActions({ employeeName }) {
  const [message, setMessage] = useState("");

  function handleClick() {
    setMessage(`You selected ${employeeName}!`);
  }

  return (
    <div className="actions">
      <button onClick={handleClick} className="button">
        Select Employee
      </button>

      {message && <p>{message}</p>}
    </div>
  );
}
