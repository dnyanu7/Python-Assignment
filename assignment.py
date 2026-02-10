# import csv


# column = ["id","name","email","age"]
# info =[ ["1","dny","dny@gmail.com",24],
#        ["2","sny","sny@gmail.com",26],
#        ["3","pny","pny@gmail.com",14],
#        ["4","kny","kny@gmail.com",17],
#        ["5","jny","jny@gmail.com",25],
#        ["6","any","any@gmail.com",20],
#        ["5","ony","ony@gmail.com",34],
# ]
# try:
#     with open("nfo.csv","w") as file:
#         data= csv.writer(file)
#         data.writerows(info)
# except:
#     print("file not found")
    


   
      





# with open("info.csv","r",newline='') as file:
#     reader=csv.reader(file)
#     header=next(reader)


# new_data=[header]

# for row in reader:
#     age = int(row[3])

#     if age>18:
#         new_data.append(row)
# for

with open("./info.csv","r") as file:
    while True:
        line= file.readline()
        if not line:
            break
        values=line.split(",")  
        if int(values[3])>18:
            with open("output_data.csv","a") as newfile:
                newfile.write(line)
        

    

      










      
