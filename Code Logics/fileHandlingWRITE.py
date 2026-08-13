# f=open("student.txt","w")      # w-> write mode , agar file exist nahi karti to new file create kar dega
# for i in range(5):
#     name=input("Enter the name: ")
#     f.write(name)               # write -> string
#     f.write("\n")               # new line ke liye
# f.close()




# ----------- writelines() , its make a LIST ------------
# f=open("student.txt","w")
# list=[]
# for i in range(5):
#     name=input("Enter the name: ")
#     list.append(name)
#     list.append("\n")               # new line ke liye
# f.writelines(list)               # writelines -> list
# f.close()



# ----------------- Student details -----------------
f=open("student.txt","w")
for i in range(2):
    name=input("Enter the name: ")
    rollno=input("Enter the roll no: ")
    marks=input("Enter the marks: ")
    f.write(name+","+rollno+","+marks+"\n")      # comma se separate kar diya
f.close()



