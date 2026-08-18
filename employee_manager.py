import json
import os

from employee import Employee

class EmployeeManager:
    def __init__(self, file_path):
        self.file_path = file_path
        self.employees = []

        self.load_employees()

    def load_employees(self):
        if not os.path.exists(self.file_path):
            self.employees = []
            return
        try:
            with open (self.file_path, "r") as file:
                data = json.load(file)
            self.employees = [
                Employee.from_dict(employee)
                for employee in data
            ]
        except json.JSONDecodeError, OSError:
            self.employees = []

    def save_employees(self):
        os.makedirs(
            os.path.dirname(self.file_path),
            exist_ok = True
        )

        data = [
            employee.to_dict()
            for employee in self.employees
        ]

        with open(self.file_path, "w") as file:
            json.dump(data, file, indent = 4)

    def generate_employee_id(self):
        if not self.employees:
            return 1001

        return max(
            employee.employee_id
            for employee in self.employees
        ) +1

    def add_employee(self, name, age, department, salary):
        employee_id = self.generate_employee_id()

        employee = Employee(
            employee_id,
            name,
            age,
            department,
            salary
        )

        self.employees.append(employee)
        self.save_employees()

        return employee

    def get_all_employees(self):
        return self.employees

    def find_employee(self, employee_id):
        for employee in self.employees:
            if employee.employee_id == employee_id:
                return employee
        return None

    def update_employee(
            self,
            employee_id,
            name = None,
            age = None,
            department = None,
            salary = None,
    ):

        employee = self.find_employee(employee_id)

        if employee is None:
            return False
        if name is not None:
            employee.name = name
        if age is not None:
            employee.age = age
        if department is not None:
            employee.department = department
        if salary is not None:
            employee.salary = salary

        self.save_employees()
        return True

    def delete_employee(self, employee_id):
        employee = self.find_employee(employee_id)
        if employee is None:
            return False

        self.employees.remove(employee)
        self.save_employees

        return True

    







