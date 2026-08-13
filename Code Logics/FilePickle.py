# #---------- pickle module ----------

# import pickle
# def write():
#     f=open("abc.dat","wb")      # wb-> write binary file
#     l=["CS","math","physics"]
#     pickle.dump(l,f)     # dump-> write karne ke liye
# write()
# print("Data written successfully")

# # ---- list and dictonary -------
# import pickle
# def write():
#     f=open("abc.dat","wb")   
#     l=["CS","math","physics"]

#     d={'Name':"madhav",'age':9999,'course':"mahabharata"}  
#     pickle.dump(l,f)
#     pickle.dump(d,f)
#     f.close()

# def read():
#     f=open("abc.dat","rb")   
#     lst=pickle.load(f)     # load-> read karne ke liye
#     dct=pickle.load(f)
#     print(lst)
#     print(dct)
#     f.close()

# write()
# print("File written successfully")
# read()
# print("File read successfully")



# WRITE MULTIPLE RECODS IN A FILE CALLED abc.dat    
# import pickle
# record=[]
# def write():
#     f=open("abc.dat","wb")   
#     while True:
#         roll=int(input("Enter roll no: "))
#         name=input("Enter name: ")
#         marks=int(input("Enter marks: "))

#         data=[roll,name,marks]
#         record.append(data)       #nested list -> record = [[roll,name,marks],[roll,name,marks],[roll,name,marks]]
#         ch=input("Y->yes, N or n->no: ")
#         if ch=='N' or ch=='n':
#             break

#     pickle.dump(record,f)

# def read():
#     f=open("abc.dat","rb")   
#     s=pickle.load(f)
#     for i in s:
#         print(i)

# #__main__
# write()   #call
# print("Data written successfully")
# read()    #call
# print("Data read successfully")


# ------------ SEARCH RECORD IN A FILE -------------
# import pickle
# record=[]
# def write():
#     f=open("abc.dat","wb")   
#     while True:
#         roll=int(input("Enter roll no: "))
#         name=input("Enter name: ")
#         marks=int(input("Enter marks: "))

#         data=[roll,name,marks]
#         record.append(data)
#         ch=input("Y->yes, N->no: ")
#         if ch=='N' or ch=='n':
#             break

#     pickle.dump(record,f)

# def search():
#     rno=int(input("Enter roll no to search: "))
#     f=open("abc.dat","rb")   

#     flag=0      # flag=0 means data nai mila hai
#     r=pickle.load(f)        # r= [[roll,name,marks],[roll,name,marks],[roll,name,marks]]
#     for i in r:
#         if i[0]==rno:        # i[0] means roll  index 0 
#             print("Roll Number found: ",i)
#             flag=1          # flag=1 means data mil gaya hai
#             break
#     if flag==0:
#         print("Roll number not found")


# def read():
#     f=open("abc.dat","rb")   
#     s=pickle.load(f)
#     for i in s:
#         print(i)

# #__main__
# write()   #call
# print("Data written successfully")
# read()    #call
# print("Data read successfully")
# search()  #call
# print("Search completed")





# ------- UPDATE DATA/RECORD IN A FILE --------
import pickle
record=[]
def write():
    f=open("abc.dat","wb")   
    while True:
        roll=int(input("Enter roll no: "))
        name=input("Enter name: ")
        marks=int(input("Enter marks: "))

        data=[roll,name,marks]
        record.append(data)
        ch=input("Y->yes, N->no: ")
        if ch=='N' or ch=='n':
            break

    pickle.dump(record,f)


def update():
    roll=int(input("Enter roll no to update: "))
    f=open("abc.dat","rb+")  # rb+ -> read and write both ke liye
    flag=0     # flag=0 means data nai mila hai
    r=pickle.load(f)        # r= [[roll,name,marks],[roll,name,marks],[roll,name,marks]]
    for i in r:
        if i[0]==roll:
            print("Data found , Update new Name & Marks :")
            i[1]=input("Enter new name: ")   # i[1] means name index 1
            i[2]=int(input("Enter new marks: "))  # i[2] means marks index 2
            flag=1     # flag=1 means data mil gaya hai
            break
    if flag==0:
        print("Roll number not found")
    else:
        f.seek(0)      # file pointer ko start me le aao, means jab haam ye search kar rahin hai tab cursore end me hai, to usko start me le aao
        pickle.dump(r,f)   # updated data ko file me write kar do
        f.close()



def read():
    f=open("abc.dat","rb")   
    s=pickle.load(f)
    for i in s:
        print(i)

#__main__
write()   #call
print("Data written successfully")
read()    #call
print("Data read successfully")
update()  #call
print("Update completed")