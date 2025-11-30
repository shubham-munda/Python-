# 3. Create a class ‘Employee’ and add salary and increment properties to it

class Employee:
    
    def __init__(self,name,employee_id,salary):
        self.name = name
        self.employee_id = employee_id
        self.current_salary =  salary
        self.increased_salary = 0

    @property
    def increment(self):
        return self.increased_salary
    
    @increment.setter
    def increment(self,percent):
        self.increased_salary = (self.current_salary * (percent/100)) + self.current_salary

    def show(self):
        print("\n--------------------------------------")
        print("\tDetails :  ")
        print(f"Employee_Name : {self.name}")
        print(f"Employee_ID : {self.employee_id}")
        print(f"Current_Salary : {self.current_salary}")
        print(f"New_Salary : {self.increased_salary}")

name = input("Enter Employee Name : ")
emp_id = input("Enter Employee ID : ")
salary = int(input("Enter Current Salary : "))
increment = int(input("Enter what percent to increase the salary : "))

obj = Employee(name,emp_id,salary)
obj.increment = increment

obj.show()