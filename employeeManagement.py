class Employee:
    def __init__(self, emp_id, name, salary, dept):
        self.emp_id = emp_id
        self.name = name
        self.salary = salary
        self.dept = dept

    def display(self):
        print("Employee ID: ",self.emp_id ,"Name: " ,self.name , "Salary: " ,self.salary ,"Department: " ,self.dept)


class EmployeeMgmtSystem:
    def __init__(self):
        self.employees_list = []

    def add_employee(self, emp_id, name, salary, dept):
        if self.find_employee(emp_id):
            print("Employee with this ID already exists.")
            return False

        emp = Employee(emp_id, name, salary, dept)
        self.employees_list.append(emp)
        print("Employee added successfully!")
        return True

    def display_employees(self):
        if not self.employees_list:
            print("No employees found.")
            return
        for emp in self.employees_list:
            emp.display()

    def find_employee(self, emp_id):
        for emp in self.employees_list:
            if emp.emp_id == emp_id:
                return emp
        return None


def main():
    ems = EmployeeMgmtSystem()
    while True:
        print("\n--- Employee Management System ---")
        print("1. Add Employee")
        print("2. Display All Employees")
        print("3. Find Employee")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            try:
                emp_id = int(input("Enter Employee ID: "))
                name = input("Enter Name: ")
                salary = float(input("Enter Salary: "))
                dept = input("Enter Department: ")
                ems.add_employee(emp_id, name, salary, dept)
            except ValueError:
                print("Invalid input! Employee ID must be an integer and Salary must be a number.")

        elif choice == "2":
            ems.display_employees()

        elif choice == "3":
            try:
                emp_id = int(input("Enter Employee ID to find: "))
                emp = ems.find_employee(emp_id)
                if emp:
                    emp.display()
                else:
                    print(f"No employee found with ID {emp_id}.")
            except ValueError:
                print("Invalid input! Employee ID must be an integer.")

        elif choice == "4":
            print("Exiting the system.")
            break

        else:
            print("Invalid choice! Please enter a number between 1 and 4.")


if __name__ == "__main__":
    main()