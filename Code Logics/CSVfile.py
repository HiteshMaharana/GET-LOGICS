# THOERY - 
# - CSV STANDS FOR COMMAN SEPARATED VALUES
# - the format is most simple and common way to store Tabular data i.e. in form of row and coloum 

# - to represent the CSV file i must be saved in .csv file extenstion 
# - when you will open this file MS-excel , it will show in the row cloum format.

# -when you open in the Text editor like notepad , the data will represent in the comma (,) as a separator

# -csv module is used for read/write in csv files.
# so, the first line of the program becomes :- import csv

# - csv.writer() : its return writer object that convert the user data into a delimited string.
# delimiter means comma (,) by default but we can change it to any other character like space, tab etc.
# - writerow() : it is used to write a single row in the csv file.
# - writerows() :used to write multiple rows in the csv file.


# --- imp note --> f=open("abc.dat","wb")
# f.close()       iss mein hamko khud file ko close karna padta hai __builtins__
# with open("abc.dat","wb") as f:   
# -- WITH statement ke andar hamko file ko close karne ki jarurat nahi hai,
# with statement khud hi file ko close kar dega


# import csv

# def write():
#     with open("abc.csv","w") as f:  # w-> create new file. if old data have then its delete and new things add,
#         obj = csv.writer(f)   # obj is a writer object
#         obj.writerow(["Roll No","Name","Marks"])  # write header in the csv file

#         while True:
#             RollNo=int(input("Enter roll no: "))
#             Name=input("Enter name: ")
#             Marks=int(input("Enter marks: "))
            
#             data=[RollNo,Name,Marks]
#             obj.writerow(data)  # write the data in the csv 
            
#             chooice=input("Y->yes, N or n->no: ")
#             if chooice=='N' or chooice=='n':
#                 break
        
# #__main__
# write()   #call
# print("Data written successfully")

# # -------- READ --------
# import csv

# def write():
#     with open("abc.csv","w",newline="") as f:  # w-> create new file. if old data have then its delete and new things add,
#         obj = csv.writer(f)   # obj is a writer object
#         obj.writerow(["Roll No","Name","Marks"])  # write header in the csv file

#         while True:
#             RollNo=int(input("Enter roll no: "))
#             Name=input("Enter name: ")
#             Marks=int(input("Enter marks: "))
            
#             data=[RollNo,Name,Marks]
#             obj.writerow(data)  # write the data in the csv 
            
#             chooice=input("Y->yes, N or n->no: ")
#             if chooice=='N' or chooice=='n':
#                 break

# def read():
#     with open("abc.csv","r") as f:
#         obj = csv.reader(f)
#         for row in obj:
#             print(row)

# #__main__
# write()   #call
# print("Data written successfully")
# read()    #call
# print("Data read successfully")



# --------------- writerows() ---------------
import csv

def write():
    with open("abc.csv","w",newline="") as f:  # w-> create new file. if old data have then its delete and new things add,
        obj = csv.writer(f)   # obj is a writer object
        obj.writerow(["Roll No","Name","Marks"])  # write header in the csv file

        while True:
            RollNo=int(input("Enter roll no: "))
            Name=input("Enter name: ")
            Marks=int(input("Enter marks: "))
            
            data=[RollNo,Name,Marks]
            obj.writerow(data)  # write the data in the csv 
            
            chooice=input("Y->yes, N or n->no: ")
            if chooice=='N' or chooice=='n':
                break 

        #writerows() :used to write multiple rows in the csv file.
        obj.writerows(data) # write the data in the csv


def read():
    with open("abc.csv","r") as f:
        obj = csv.reader(f)
        for row in obj:
            print(row)

#__main__
write()   #call
print("Data written sucessfully")