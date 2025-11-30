class Employee:
    company = "Google"
    name = "ROhit"
harry = Employee()
harry.company
Employee.company = "Youtube"
harry.name = "Shubham"
harry.salary = "10cr"

print(harry.company)
print(Employee.company)
print(harry.name)
print(harry.salary)