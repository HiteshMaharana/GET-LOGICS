a=[]
size=int(input("Enter the size of the list: "))
for i in range(size):
    val=int(input("Enter the number: "))
    a.append(val)

even=0
odd=0
for i in range(size):
    if a[i]%2==0:
        even=even+1         #e.g-> even = 0+1 = 1 , even = 1+1 = 2 , even = 2+1 = 3 , even = 3+1 = 4
    else:
        odd=odd+1           # odd = 0+1 = 1 , odd = 1+1 = 2 , odd = 2+1 = 3 , odd = 3+1 = 4

print("The number of even elements is: ",even)
print("The number of odd elements is: ",odd)