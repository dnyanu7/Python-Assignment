class Employee:
    def __init__(self, id, name, email):
        self.id = id
        self.name = name
        self.email = email

    def __str__(self):
        return f"{self.id},{self.name},{self.email}"
    
def is_valid_email(email):
        return email.endswith('marsh.com') or email.endswith('mmc.com')
    
def is_valid_name(name):
        return name.isalpha() and len(name) > 0
    
def is_unique_id(id, employees):
        return all(emp.id != id for emp in employees)
    
n = int(input("enter no of data : "))
i=0
with open("employee_data.csv","a") as employee:
    while True:  
        id = int(input("Enter employee ID: "))
        name = input("Enter employee name: ")
        email = input("Enter employee email: ")  

        # if not is_unique_id(id, employees) or not is_valid_name(name) or not is_valid_email(email):
        #     if not is_unique_id(id, employees):
        #         print("id must be unique. Please enter a different ID.")
        #     if not is_valid_name(name):
        #         print("Name must be non-empty and contain only alphabetic characters.")
        #     if not is_valid_email(email):
        #         print("Email must end with 'marsh.com' or 'mmc.com'.")
        #     continue 

        emp = Employee(id, name, email)
        employee.write(str(emp)+"\n")
        break

# with open("employee_data.csv","a") as employee, open("marsh_data.csv","a") as marsh_data, open("mmc_data","a") as mmc_data:
#                 for emp in employees:
#                     employee.write("ID,Name,Email\n")
#                     employee.write(f"{emp}\n") 

#                     if emp.email.endswith('marsh.com'):
#                         marsh_data.write(f"{emp}\n")
#                     elif emp.email.endswith('mmc.com'):
#                         mmc_data.write(f"{emp}\n")
#                 print(employees)
               