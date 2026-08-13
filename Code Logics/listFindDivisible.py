l=list(eval(input("Enter the list: ")))
k=0

for i in l:
    if (i%3==0 and i%6==0 and i%9==0):
        print(i,"is divisible by 3,6 and 9")
        k=k+1
if k>=0:
    print("Total count of elements divisible by 3,6 and 9 is: ",k)
else:
    print("No element is divisible by 3,6 and 9")