#---------- DATA FILE HANDLING -----------

# myfile= open("story.txt","r")
# str=myfile.read(500)
# print(str)



# --------- readline() method is used to read the file line by line and store it in a list -----------
# myfile= open("story.txt","r")
# str=myfile.readline()
# print(str)



# ----------- readlines() method is used to read the file line by line and store it in a list -----------
# myfile= open("story.txt","r")
# str=myfile.readlines()
# print(str)




# ----------- using loop to read the file line by line -----------
# myfile= open("story.txt","r")
# str=" "      # space ek varible add  hai , sp jo new text hoga wo strore ho jayega iss mein
# while str:
#     str=myfile.readline()
#     print(str,end=' ')     # end='' is used to avoid the new line after each line is printed
# myfile.close()



# ----------------- lenght -----------------
# myfile= open(r"story.txt","r")          # r-> raw string , matlab ki backslash ko ignore karne ke liye
# s=myfile.read()
# size=len(s)
# print("Size=",size)
# myfile.close()              # size=183



# ----------- readlines ,data type= list -----------
file=open(r"story.txt","r")
s=file.readlines()
size=len(s)
print("Number of lines=",size)
file.close()              # Number of lines= 4