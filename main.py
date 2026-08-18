from employee_manager import EmployeeManager
manager = EmployeeManager("data/employees.json")

while True:
    print("\n--- Employee Management System ---")
    print("1. Add Employee")
    print("2. View All Employees")
    print("3. Find Employee")
    print("4. Update Employee")
    print("5. Delete Employee")
    print("6. Exit")

    choice = input("Enter your choice: ")\

    if choice =="1":
        name = input("Enter employee name: ")
        age = int(input("Enter age: "))
        department = input("Enter department: ")
        salary = float(input("Enter salary: "))

        employee = manager.add_employee(
            name,
            age,
            department,
            salary
        )

        print(f"Employee {employee.employee_id} added successfully.")

    elif choice =="2":
        employees = manager.get_all_employees()

        if not employees:
            print("No employees found.")
        else:
            for employee in employees:
                print(employee.to_dict())

    elif choice =="3":
        employee_id = int(input("Enter Employee ID: "))

        employee = manager.find_employee(employee_id)
        if employee is None:
            print("Employee not found.")
        else:
            print(employee.to_dict())

    elif choice == "4":
        employee_id = int(input("Enter employee ID: "))
        name = input("Enter new name (press Enter to keep current): ")
        age = input("Enter new age (press Enter to keep current): ")
        department = input("Enter new department (press Enter to keep current): ")
        salary = input("Enter new salary (press Enter to keep current): ")

        name = name if name else None
        age = age if age else None
        department = department if department else None
        salary = salary if salary else None

        success = manager.update_employee(
            employee_id,
            name,
            age,
            department,
            salary
        )
        if success:
            print("Employee updated successfully.")
        else:
            print("Employee not found.")

    elif choice == "5":
        employee_id = int(input("Enter employee ID: "))
        success = manager.delete_employee(employee_id)
        if success:
            print("Employee deleted successfully.")
        else:
            print("Employee not found.")


            