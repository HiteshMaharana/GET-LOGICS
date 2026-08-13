#------------------- csv file having tab delemiter -----------------
# import csv
# with open("abc.csv","w+",newline="") as f:  # file open (write + read mode), newline="" extra blank line rokta hai
    
#     w=csv.writer(f)     # writer object banaya (data likhne ke liye)
#     w.writerow(["domain","name","age"])
#     w.writerow(["cse","googly","19"])
#     w.writerow(["cse","jin-wo","21"])
#     f.seek(0)       # courser/pointer ko start pe le aaya (taaki ab read kar sake) 

#     r=csv.reader(f)
#     l=list(r)

#     for i in l:        #'l' ka value i mein store
#         for j in i:     # 'i' ka value ab j mein store hai
#             print(j, end="\t")      # 'j' mein jo data hai wo,row tab space ke sath show hoga
#         print()        #extra new line




#---------------------- csv file with initial space after a delimeter and remove those initial spaces-----------------
# import csv
# with open("abc2.csv","w+",newline="")as f:
#     w=csv.writer(f)
#     w.writerow(["fav show","fav charector","power"])
#     w.writerow(["power ranger","red ranger","fire blaster"])
#     w.writerow(["ninja hattori","hatorri","ninja star"])
#     f.seek(0)

#     r=csv.reader(f)
#     l=list(r)

#     for i in l:
#         for j in i:
#             print(j.lstrip(), end="\t") #lstrip() = left strip,  left side ke spaces hata ke print
#         print()

#         #j = "   googly"
#         # print(j.lstrip())
#         # op-googly



#------------------------ read specific column , print the column content ---------------------------------
# import csv
# with open("abc.csv","w+",newline="")as f:
#     w=csv.writer(f)
#     w.writerow(["superhero","avility"])
#     w.writerow(["iron-man","iron suite"])
#     w.writerow(["spider-man","spider web"])
#     f.seek(0)

#     r=csv.reader(f)
#     l=list(r)

#     check=int(input("Enter the index for see data , 0 or 1 :"))

#     for i in range(0,len(l)):
#         if check < len(l[i]):
#             print(l[i][check],end="")
#         print()


#---------------------write python dictionary to csv , after that read it & display content ------------------
# import csv 

# d = eval(input("Enter dictionary: "))   # example: {"googly":19,"jin":21}

# with open("abc2.csv", "w", newline="") as f:
#     w = csv.writer(f)
    
#     w.writerow(["name", "age"])        # header
    
#     for name, age in d.items():       # dictionary loop
#         w.writerow([name, age])       # row write


# with open("abc2.csv", "r") as f:
#     r = csv.reader(f)
    
#     l = list(r)                        # CSV → list of lists
    
#     for i in l:                        # outer loop (row)
#         for j in i:                    # inner loop (column)
#             print(j, end="\t")         # print element
#         print()                        # next line



#----------------------------- read each list in csv , print a list of string --------------------
# import csv
# with open("abc3.csv","w",newline="")as f:
#     w=csv.writer(f)
#     w.writerow(["name","age","hobby"])
#     w.writerow(["googly","19","sketching"])
#     w.writerow(["naruto","17","hokage"])
#     f.seek(0)

# with open("abc3.csv","r",newline="")as f:
#     r=csv.reader(f)
#     l=list(r)
#     for i in l:
#         print(i)



#----------------------- read the csv , print all conect in reverse order -----------------
# import csv
# with open("abc3.csv","w",newline="")as f:
#     w=csv.writer(f)
#     w.writerow(["name","age","hobby"])
#     w.writerow(["googly","19","sketching"])
#     w.writerow(["naruto","17","hokage"])
#     f.seek(0)

# with open("abc3.csv","r",newline="")as f:
#     r=csv.reader(f)
#     l=list(r)
#     l.reverse()
#     for i in l:
#         for j in i:
#             print(j,end="\t")
#         print()


