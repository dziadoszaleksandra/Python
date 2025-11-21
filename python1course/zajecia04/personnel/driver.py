from .employee import Employee

class Driver(Employee):
    def __init__(self, first_name: str, last_name: str, employee_id: int, salary: float,
                 license_number: str, qualifications: list):

        super().__init__(first_name, last_name, employee_id, salary)
        self.license_number = license_number
        self.qualifications = qualifications

    def display_info(self):
        qualifications_joined = ', '.join(self.qualifications)
        return (f"Driver ID: {self.employee_id}, Name: {self.first_name} {self.last_name}, "
                f"Salary: {self.salary}, License Number: {self.license_number}, "
                f"Qualifications: {qualifications_joined}")

    def __str__(self):
        return f"Driver({self.first_name} {self.last_name}, ID: {self.employee_id}, License: {self.license_number})"

    def __repr__(self):
        return (f"Driver('{self.first_name}', '{self.last_name}', {self.employee_id}, "
                f"{self.salary}, '{self.license_number}', {self.qualifications})")



if __name__ == "__main__":
    driver1 = Driver("Jane", "Smith", 1, 12000.00, "LIC1001", ["BLS"])
    print(driver1.display_info())
