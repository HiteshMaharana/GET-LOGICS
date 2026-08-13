l=list(eval(input("Enter the list: ")))
k=[]
for i in l:
    if (i%5==0):
        i=i**2
    k.append(i)
print("Updated list is: ",k)