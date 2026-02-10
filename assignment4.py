class Employee:
    def __init__(self, id, name, email):
        self.id = id
        self.name = name
        self.email = email

    def __hash__(self):
        return hash(self.id)

    def __eq__(self, o):
        return self.id.__eq__(o.id)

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

employees=[]

for i in range(n):
    id = int(input("Enter employee ID: "))
    name = input("Enter employee name: ")
    email = input("Enter employee email: ")

    employees.append(Employee(id, name, email))

with open("employee_data.csv","a") as employee, open("marsh_data.csv","a") as marsh_data, open("mmc_data.csv","a") as mmc_data:

            while True:
                if not employees:
                    break      

                for emp in employees:
                    employee.write("ID,Name,Email\n")
                    employee.write(f"{emp}\n") 
                print(employees)
                break