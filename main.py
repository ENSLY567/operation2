f=open("computer.txt" , "w")
f.write("hello this is a test file.\n")
f.write("this file is created for testing purposes.\n")
f.write("We will add multiple lines to this file.\n")
f.write("this is the fourth line of the file.\n")
f.close()


f=open("computer.txt" , "r")
data=f.readline(1000)
print(data)
f.close()