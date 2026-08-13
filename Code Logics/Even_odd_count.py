
num = int(input("Enter the number :"))
even =0
odd=0
while num>0:
    val = num%10

    if val % 2 ==0:
        even = even +1

    else:
        odd= odd+1

    num =num//10

print("Even is :",even)
print("Odd is:",odd)
