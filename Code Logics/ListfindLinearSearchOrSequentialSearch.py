a=[]
size=int(input("Enter the size of the list: "))
for i in range(size):
    val=int(input("Enter the element: "))
    a.append(val)

key=int(input("Enter the element to be searched: "))
flag=0
for i in range(size):
    if a[i]==key:
        flag=1
        pos=i+1         # position of the element in the list, i+1 for reason that list index start from 0 but position start from 1
        break

if flag==1:
    print("Element found at position: ",pos)
else:
    print("Element not found in the list")