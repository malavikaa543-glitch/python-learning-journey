DROP TABLE IF EXISTS practice_employees;
DROP TABLE IF EXISTS practice_departments;

CREATE TABLE practice_departments (
    department_id INT PRIMARY KEY,
    department_name VARCHAR(100) UNIQUE NOT NULL
);

CREATE TABLE practice_employees (
    employee_id INT PRIMARY KEY,
    employee_name VARCHAR(100) NOT NULL,
    age INT CHECK (age >= 18),
    salary NUMERIC(10,2) CHECK (salary > 0),
    department_id INT,
	FOREIGN KEY (department_id) 
	REFERENCES practice_departments(department_id)
);

INSERT INTO practice_departments
VALUES
(1, 'IT'),
(2, 'HR'),
(3, 'Finance'),
(4, 'Marketing');

INSERT INTO practice_employees
VALUES
(101, 'Ravi', 24, 30000, 1),
(102, 'Priya', 25, 40000, 1),
(103, 'Arun', 22, 25000, 2),
(104, 'Divya', 28, 45000, 3),
(105, 'Kumar', 26, 35000, 3);

SELECT
    e.employee_id,
    e.employee_name,
    d.department_name,
    e.salary
FROM practice_employees e
INNER JOIN practice_departments d
ON e.department_id = d.department_id;

SELECT
    d.department_name,
    COUNT(e.employee_id) AS total_employees,
    COALESCE(AVG(e.salary), 0) AS average_salary
FROM practice_departments d
LEFT JOIN practice_employees e
ON d.department_id = e.department_id
GROUP BY d.department_id, d.department_name;

SELECT
    d.department_name,
    MAX(e.salary) AS highest_salary
FROM practice_departments d
LEFT JOIN practice_employees e
ON d.department_id = e.department_id
GROUP BY d.department_id, d.department_name;

--test_1
INSERT INTO practice_employees
VALUES (101, 'John', 25, 30000, 1);
ROLLBACK;

--test2
INSERT INTO practice_employees
VALUES (106, 'Sam', 15, 20000, 1);
ROLLBACK;

--test3
INSERT INTO practice_departments
VALUES (5, 'IT');
ROLLBACK;

--test4
INSERT INTO practice_employees
VALUES (107, 'David', 24, 30000, 99);
ROLLBACK;

--test5
INSERT INTO practice_departments
VALUES (6, NULL);
ROLLBACK;

--TEST6
BEGIN;

UPDATE practice_employees
SET salary = 60000
WHERE employee_id = 101;

SELECT * FROM practice_employees
WHERE employee_id = 101;

ROLLBACK;

SELECT * FROM practice_employees
WHERE employee_id = 101;
ROLLBACK;