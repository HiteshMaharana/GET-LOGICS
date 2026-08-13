f=open("student.txt","a")      # a-> append mode , agar file exist nahi karti to new file create kar dega
for i in range(2):
    name=input("Enter the name: ")
    rollno=input("Enter the roll no: ")
    marks=input("Enter the marks: ")
    f.write(name+","+rollno+","+marks+"\n")      # comma se separate kar diya
f.close()