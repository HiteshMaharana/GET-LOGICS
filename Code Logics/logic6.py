#------------------------------------- read the last n lines ---------------------------

# f=open("text.txt","w")  
# # file "text.txt" ko write mode ("w") mein open kiya
# # agar file exist nahi karti to create hogi, agar hai to overwrite hogi

# f.write("line1\n")  
# # file ke andar "line1" likha + "\n" matlab next line

# f.write("line2\n")  
# # next line mein "line2" likha

# f.write("line3\n")  
# # next line mein "line3" likha

# f.write("line4\n")  
# # next line mein "line4" likha

# f.write("line5\n")  
# # next line mein "line5" likha

# f.close()  
# # file ko close kiya (important hai data save hone ke liye)

# # ------------------ ab read kar rahe hain ------------------

# f=open("text.txt","r")  
# # file ko read mode ("r") mein open kiya

# see=f.readlines()  
# # saari lines ko list ke form mein read kiya
# # example: ['line1\n','line2\n','line3\n','line4\n','line5\n']

# n=int(input("Enter the number:"))  
# # user se ek number liya (integer type mein)

# for i in see[n:]:  
# # list slicing use ho raha hai
# # see[n:] matlab nth index se end tak ki lines

#     print(i.strip())  
#     # i.strip() newline (\n) hata deta hai
#     # clean output print hota hai

# f.close()  
# # file fir se close ki



#------------------------------------- read file line by line then store it in list ------------------------------------
# with open("text.txt","w") as f:
#     f.write("Krishna\n")
#     f.write("Radha\n")
#     f.write("Baldau\n")
#     f.write("Subhadra\n")

# m= open("text.txt","r")
# l=[]
# for i in m:
#     l.append(i.strip())
# m.close()
# print(l)



#------------------------- count the frequency of words in file ----------------------------------------------------
# f = open("text.txt", "w")        # file ko write mode me open kiya (new file ban jayegi)

# f.write("Googly\n")             # "Googly" likha + next line
# f.write("Jin-wo\n")             # "Jin-wo" likha
# f.write("ashta\n")              # "ashta" likha
# f.write("goku\n")               # "goku" likha

# f.close()                       # file close (data save ho gaya)


# m = open("text.txt", "r")       # file ko read mode me open kiya
# o = m.read()                    # pura file content ek string me le liya

# j = o.split()                   # string ko words list me convert kiya

# k = {}                          # empty dictionary banayi (word count ke liye)


# for i in j:                     # har word pe loop chal raha hai
    
#     if i in k:                 # check: word pehle se dictionary me hai kya?
#         k[i] += 1             # haan hai → count +1
#     else:
#         k[i] = 1              # nahi hai → first time hai → count = 1


# for i in k:                    # dictionary ke har word ke liye
#     print(i, ":", k[i])        # word aur uska count print

# m.close()                      # file close






#-------------------------------- copy the content of file into another file -----------------------------------------
# f=open("abc.txt","w")       #Data add
# f.write("Krishna\n")
# f.write("Arjun\n")
# f.close()

# see=open("abc.txt","r")     #data read mode 
# l=see.readlines()           #l store data in list format
# see.close()

# copy=open("abc2.txt","w+")   # new txt file and old data delete & new are added
# copy.writelines(l)             # 'l' data copy on the abc2.txt file              
# copy.close()


# re=open("abc2.txt","r")     # read mode open 
# print(re.read())            #its print the new data of abc2.txt
# re.close()




#--------------------------- create 2 file , add data and combine the same line and print on the 3rd file -----------------------
# f=open("abc.txt","w")
# f.write("krishna\n")
# f.write("arjun\n")
# f.close()

# f2=open("abc2.txt","w")
# f2.write("radha\n")
# f2.write("karn\n")
# f2.close()

# #----read mode------
# f=open("abc.txt","r")
# f2=open("abc2.txt","r")

# l=f.readlines()        # f file data on l ->lines list me store (['krishna\n','arjun\n'])
# l2=f2.readlines()      # f2 file data on l2


# #----3rd file open and combine 2 file of lines --------
# f3=open("abc3.txt","w")


# for i in range(len(l)):                     #l1[0].strip() → 'Krishna'   # \n hata diya
#     line = l[i].strip() + " " + l2[i].strip()       #line = 'Krishna' + " " + 'Radha' ->line = "Krishna Radha"
#     f3.write(line+"\n")


# f.close()
# f2.close()
# f3.close()

# #---- print ---
# f3=open("abc3.txt","r")
# print(f3.read())
# f3.close()


#-----take a text file as a input , return number of words in given text file ------
# f=open("abc.text","w")
# f.write("Madhav\n")
# f.write("Yudh\n")
# f.close()

# f=open("abc.txt","r")
# s=f.read()              # "Madhav\nYudh\n"

# word=s.split()          # ['Madhav', 'Yudh']

# print("Number of words:",len(word))     #lengh
# f.close()



#------------------ vowel and consonent on the file check --------------------------------
# f=open("abc.txt","w")
# f.write("Madhav\n")
# f.write("Yudh\n")
# f.close()

# f=open("abc.txt","r")
# store=f.read()      #store the abc.txt data

# v=0
# c=0

# for i in store:
#     # if i.isalpha():
#     if i in "aeiouAEIOU":
#         v+=1
#     else:
#         c+=1

# print("vowels:",v)
# print("consonents:",c)

# f.close()


#------------------------- 