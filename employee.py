from datetime import datetime

class Employee:

    company = "ABC technologies"

    def __init__(self, employee_id, name, age, department, salary):
        self.employee_id = employee_id
        self.name = name
        self.age = age
        self.department = department
        self.__salary = salary
        self.created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    @property
    def salary(self):
        return self.__salary

    @salary.setter
    def salary(self, new_salary):
        if new_salary < 0:
            raise ValueError("Salary cannot be negative.")

        self.__salary = new_salary

    def to_dict(self):
        return {
            "employee_id" : self.employee_id,
            "name" : self.name,
            "age" : self.age,
            "department" : self.department,
            "salary" : self.salary,
            "created_at" : self.created_at
        }

    @classmethod
    def from_dict(cls,data):
        employee = cls(
            data["employee_id"],
            data["name"],
            data["age"],
            data["department"],
            data["salary"],
        )

        employee.created_at = data["created_at"]

        return employee
    