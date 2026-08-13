s= set(eval(input("Enter the set: ")))
k=set()
print("Original set is: ",s)
print("Adding the same content to the set: ")
for i in s:
    k.add(i)
    print(k)
print("Copided set is: ",k)