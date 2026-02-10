# class employee:
#     def __init__(self,id,name,email):
#         self.id=id
#         self.name=name
#         self.email=email
        
#     def main():
#         n=int(input("enter user data"))
#         employee_list=[]
 
#         for in range(n):

#             emp.id=int(input("enter id"))
#             emp.name=(input("enter name"))
#             emp.email=(input("enter email"))
#             emp = employee(emp_id, emp_name, emp_email)
#             employee_list.append(emp)

#         for emp in employee_list:
#             print(f"ID: {emp.id}, Name: {emp.name}, Email: {emp.email}")

#         # with open("assignment2.csv","a") as file:
#         #     while True:
#         #         if not Employees:
#         #             break
#         #         data=Employees.write()

#         # file.write(Employees)
   
# employee.main()
# # def __str__():
# #     return self.id,self.name,self.email

# # with open("assignment2.csv","a") as file:
# #     data=file.write(info)
# #   

class student:
    def __init__(self, id,name, marks):
        self.id = id
        self.name = name 
        self.marks= marks   

    def __str__(self):
        return f"{self.id},{self.name},{self.marks}"
    
    def __is_valid_employee_id__(id):
        return id>0
    def __valid__name (name):
        return name.isalpha() and len(name)>0
    
    # def __valid_marks__(marks):
    #     return 0<=marks<=100
    
    

    n = int(input("enter no of data : "))

    employees=[]
    i=0

    employee_id = int(input("Enter employee ID: "))
    name = input("Enter employee name: ")
    email = input("Enter employee email: ")

    with open("employee_data.csv","a") as employee, open("marsh_data.csv","a") as marsh_data, open("mmc_data","a") as mmc_data:
            while True:
                if not employees:
                    break

            employee.write(employees)

            print(employees)
   
        

    # for student in range(n):
    #        student.id=int(input("enter student id : "))
    #        student.name=int(input("enter student name : "))
    #        student.marks=int(input("enter student marks : "))

        


