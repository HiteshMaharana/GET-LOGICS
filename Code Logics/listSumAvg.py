l=list(eval(input("Enter the list: ")))
sum =0
k=len(l)

for i in l:
    sum =sum+i

avg= sum/k
print("The sum of the list is: ",sum)
print("The average of the list is: ",avg)