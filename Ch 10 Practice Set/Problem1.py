# Create a class “Programmer” for storing information of few programmers
# working at Microsoft.

class Programmer:
    def __init__ (self,name,employee_id,project):
        self.name = name
        self.employee_id = employee_id
        self.project_name = project
    
    def display_info(self):
        print(f"Employee Name : {self.name}")      
        print(f"Employee ID : {self.employee_id}")        
        print(f"Project Name : {self.project_name}")
        print()        

Programmer1 = Programmer("Shubham","23052189","Project_Alpha")
Programmer2 = Programmer("Vikhala",23052099,"Project_Avanger")

Programmer1.display_info()
Programmer2.display_info()