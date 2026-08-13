l=list(eval(input("Enter the list: ")))
k=[]
for i in l:
    if (i not in k):
        k.append(i)
print("The list after removing duplicates is: ",k)