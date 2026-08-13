a= list(eval(input("Enter the integer: ")))
b= list(eval(input("Enter the string: ")))
k=[]
for i in range(len(a)):
    k.append(a[i])
    k.append(b[i])
print("The numbers is:",k)