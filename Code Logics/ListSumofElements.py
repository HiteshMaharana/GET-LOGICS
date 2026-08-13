a=[]
size=int(input("Enter the size of the list: "))
for i in range(size):
    val=int(input("Enter the number: "))
    a.append(val)
# print("The list is: ",a)

sum=0
for i in range(size):
    sum=sum+a[i]
print("The sum of the elements is: ",sum)