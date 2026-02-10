# greet = lambda name, age :  f"hello, {name}" if age>18 else "no hello to you in this bar"

# def greet(name):
#     return f"hello, {name}"

# breakpoint()

# def areaOfCircle(r, pi=3.14):
#     return pi*r*r

# def areaOfRectangle(l, b):
#     return l*b

# def area(shape):
#     if shape=="circle":
#         return lambda r, pi=3.14 : pi*r*r
#     elif shape=="rectangle":
#         return lambda l, b : l*b
#     else:
#         return False
    
# circleArea = area("circle")
# print(circleArea(10))





# Library Method (Designed by Sr. Dev)

# def startProcess(documents, theprocess):
#     if len(documents)>0:
#         for doc in documents:
#             # Validate each doc
#             theprocess(doc)
#     else:
#         print("Invalid Docs")


# # User defined methods (Designed by Shadow Dev)

# def recruitment(doc):
#     print(f"Print the {doc}")
#     print(f"Save the {doc} to recruited employees repo.")

# def termination(doc):
#     print(f"Print the {doc}")
#     print(f"Save the {doc} to terminated employees repo.")

# startProcess(["Resume", "PastSalarySlips", "DegreeCertficates"], recruitment)

numbers = [12,23,34,45,11,78,98]

def myFilterLogic(n):
    return n if n%2==0 else False

filter( myFilterLogic , numbers )

# def filterCondition(num):
#     if num%2==0:
#         return num
    
# breakpoint()




# new_numbers = filter(lambda n : n%2==0, numbers)

# print(list(new_numbers))