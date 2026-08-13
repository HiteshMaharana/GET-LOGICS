# we have 0 and 1 then it sum → 0+1=1 → 1+1=2 → 1+2=3 → 2+3=5 → and so on,like:- 0, 1, 1, 2, 3, 5, 8, 13, 21, 34   

n= int(input("Enter the number:"))
x=0
y=1
z=0
while(z<=n):
    print(z)
    x=y
    y=z
    z=x+y

# DRY RUN
# n=10
# x=0
# y=1
# z=0

# while(0<=10):                       # condition true
#     print(0)                        # print 0
#     x=1                             # y=1 -> x = y = 1 -> x = 1
#     y=0                             # z=0 -> y = z = 0 -> y = 0
#     z=1                             # x=0, y=1  -> z = x+y = 1+0 = 1 -> z = 1

# # again its go to the loop
# while(1<=10):                       # condition true
#     print(1)                        # print 1
#     x=0                             # y=0 -> x = y = 0 -> x = 0
#     y=1                             # z=1 -> y = z = 1 -> y = 1
#     z=1                             # x=1, y=0  -> z = x+y = 1+0 = 1 -> z = 1

# # again its go to the loop
# while(1<=10):                       # condition true
#     print(1)                        # print 1
#     x=1                             # y=1 -> x = y = 1 -> x = 1
#     y=1                             # z=1 -> y = z = 1 -> y = 1
#     z=2                             # x=1, y=1  -> z = x+y = 1+1 = 2 -> z = 2

# # again its go to the loop
# while(2<=10):                       # condition true
#     print(2)                        # print 2
#     x=1                             # y=1 -> x = y = 1 -> x = 1
#     y=2                             # z=2 -> y = z = 2 -> y = 2
#     z=3                             # x=1, y=2  -> z = x+y = 1+2 = 3 -> z = 3