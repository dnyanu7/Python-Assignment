n = 3

with open("input.txt","w") as file:
     for i in range(n):
         user_input= input(f"please enter something : ")
         file.write(user_input + "\n")

with open("input.txt", "r") as file:
    saved_inputs = file.readlines()

# print("\nwhat you put:")
# for line in saved_inputs:
#     print(line.strip())  

