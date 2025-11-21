class Employee:
    
    def __init__(self, first_name: str, last_name: str, employee_id: int, salary: float):
        self.first_name = first_name
        self.last_name = last_name
        self.employee_id = employee_id
        self.salary = salary

    def display_info(self):
        print(f"Employee ID: {self.employee_id}, Name: {self.first_name} {self.last_name}, Salary: {self.salary} zł")

    def update_salary(self, new_salary: float):
        self.salary = new_salary
        print(f"Updated salary: {new_salary}")

    def __str__(self):
        return f"Employee({self.first_name} {self.last_name}, ID: {self.employee_id})"

    def __repr__(self):
        return f"Employee('{self.first_name}', '{self.last_name}', {self.employee_id}, {self.salary})"
