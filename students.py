class student:
    def __init__(self, id,name, marks):
        self.id = id
        self.name = name 
        self.marks= marks   

    def __repr__(self):
        return f"Studentid: {self.id}, Studentname: {self.name}, Marks: {self.marks}"
    
    def __is_valid_student_id__(id):
        return id>0
    def __valid__name (name):
        return name.isalpha() and len(name)>0
    
    def __valid_marks__(marks):
        return 0<=marks<=100
    
    def main():

       n = int(input("enter no of students : "))

       students=[]

       for student in range(n):
           student.id=int(input("enter student id : "))
           student.name=int(input("enter student name : "))
           student.marks=int(input("enter student marks : "))

         

