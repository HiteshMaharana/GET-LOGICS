l=list(eval(input("Enter the list: ")))
max1=0
max2=0
for i in l:
    if i > max1:
        max2 = max1
        max1 = i
    elif i > max2 and i!= max1:
        max2 = i

min1= max1
min2= max1
for i in l:
    if i <min1:
        min2 = min1
        min1=i

    elif i <min2 and min1!=i:
        min2 = i
print("Second largest element is: ",max2)
print("Second smallest element is: ",min2)
