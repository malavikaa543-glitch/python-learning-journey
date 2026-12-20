class Employee:
    def __init__(self, emp_id, name, age, salary, department):
        self.emp_id = emp_id
        self.name = name
        self.age = age
        self.salary = salary
        self.department = department
    def display_details(self):
        print("\nEMPLOYEE DETAILS")
        print("Employee ID:", self.emp_id)
        print("Name:", self.name)
        print("Age:", self.age)
        print("Salary:", self.salary)
        print("Department:", self.department)

class EmployeeManagement:
    def __init__(self):
        self.employees = []
    def add_employee(self):
        emp_id = int(input("Enter Employee ID: "))
        for employee in self.employees:
            if employee.emp_id == emp_id:
                print("Employee ID already exists!")
                return
        name = input("Enter Employee Name: ")
        age = int(input("Enter Employee Age: "))
        salary = float(input("Enter Employee Salary: "))
        department = input("Enter Department: ")

        employee = Employee(emp_id, name, age, salary, department)

        self.employees.append(employee)

        print("\nEmployee added successfully!")
    def view_employees(self):

        if len(self.employees) == 0:
            print("\nNo employee records found.")
            return

        print("\nALL EMPLOYEE RECORDS")

        for employee in self.employees:
            employee.display_details()
    def search_employee(self):
        emp_id = int(input("Enter Employee ID to search: "))

        for employee in self.employees:
            if employee.emp_id == emp_id:
                print("\nEmployee found!")
                employee.display_details()
                return
            
        print("\nEmployee not found.")
    def update_employee(self):
        emp_id = int(input("Enter Employee ID: "))
        for employee in self.employees:
            if employee.emp_id == emp_id:
                new_salary = float(input("Enter New Salary: "))
                employee.salary = new_salary
                print("\nSalary updated successfully!")
                return
        print("\nEmployee not found.")
    def delete_employee(self):
        emp_id = int(input("Enter Employee ID to delete: "))
        for employee in self.employees:
            if employee.emp_id == emp_id:
                self.employees.remove(employee)
                print("\nEmployee deleted successfully!")
                return
        print("\nEmployee not found.")

management = EmployeeManagement()

while True:

    print("\nEMPLOYEE MANAGEMENT SYSTEM")
    print("1. Add Employee")
    print("2. View All Employees")
    print("3. Search Employee")
    print("4. Update Employee Salary")
    print("5. Delete Employee")
    print("6. Exit")
    choice = input("Enter your choice: ")

    if choice == "1":
        management.add_employee()
    elif choice == "2":
        management.view_employees()
    elif choice == "3":
        management.search_employee()
    elif choice == "4":
        management.update_employee()
    elif choice == "5":
        management.delete_employee()
    elif choice == "6":
        print("\nThank you for using Employee Management System!")
        break
    else:
        print("\nInvalid choice! Please enter 1 to 6.")
    input("\nPress Enter to continue...")
