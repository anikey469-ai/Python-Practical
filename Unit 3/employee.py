# Create a base class Employee with attributes ( emp_
# id,
# name, department, base
# _
# salary) and methods
# calculate
# _
# salary() and display_
# info(). Derive
# three subclasses: FullTimeEmployee (adds HRA, DA,
# bonus), PartTimeEmployee (hourly rate × hours worked),
# and Intern (fixed stipend with attendance factor). Override
# methods appropriately, store mixed objects in a list, and
# generate a polymorphic monthly payroll report with total
# expenditure.




class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(self.emp_id, self.name, self.department,
              self.calculate_salary())


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, dept, salary, hra, da, bonus):
        super().__init__(emp_id, name, dept, salary)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, dept, rate, hours):
        super().__init__(emp_id, name, dept, 0)
        self.rate = rate
        self.hours = hours

    def calculate_salary(self):
        return self.rate * self.hours


class Intern(Employee):
    def __init__(self, emp_id, name, dept, stipend, attendance):
        super().__init__(emp_id, name, dept, stipend)
        self.attendance = attendance

    def calculate_salary(self):
        return self.base_salary * self.attendance / 100


# Employee Objects
employees = [
    FullTimeEmployee(101, "Aniket", "IT", 30000, 5000, 3000, 2000),
    PartTimeEmployee(102, "Rahul", "HR", 500, 40),
    Intern(103, "Aman", "AI", 10000, 90)
]


# Payroll Report
print("\n======= MONTHLY PAYROLL REPORT =======")

total = 0

for emp in employees:
    emp.display_info()
    total += emp.calculate_salary()

print("-------------------------------------")
print("Total Expenditure:", total)
print("=====================================")
