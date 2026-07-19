name=input("Enter the students name : ")
marks=input("Enter the marks : ")

f=open("file.txt" ,"a")
f.write(name)
f.write("\n")
f.write(marks)
f.write("\n")
f.close()

print("Marks added succesfuly")