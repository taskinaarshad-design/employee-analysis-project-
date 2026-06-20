main.py
# Employee Data Analysis Project

employees = [
    {"name": "Ali", "salary": 50000},
    {"name": "Sara", "salary": 60000},
    {"name": "Ahmed", "salary": 45000}
]

# COUNT
employee_count = len(employees)

# SUM
total_salary = sum(emp["salary"] for emp in employees)

# SUBTRACTION
salary_difference = employees[1]["salary"] - employees[0]["salary"]

# IF CONDITION
if total_salary > 150000:
    status = "Budget Limit Exceeded"
else:
    status = "Budget Within Limit"

# OUTPUT
print(f"Employee Count: {employee_count}")
print(f"Total Salary: {total_salary}")
print(f"Salary Difference: {salary_difference}")
print(f"Status: {status}")
