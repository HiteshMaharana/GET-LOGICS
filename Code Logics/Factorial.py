# 5! = 5x4x3x2x1 = 120

num = int(input("Enter the number:"))
fact = 1

while(num>0):
    fact = fact * num
    num = num - 1
print("Factorial is: ",fact)


# DRY RUN
# num = 5
# factorial = 1

# while (5>0):                            #true
#     fact= 1 * 5                         #factorial = 5
#     num = 5 - 1                         #num = 4

# agin its go to the loop
# num = 4
# fact=1
# while(4>0):                             #true
#     fact= 5 * 4                         #factorial = 20
#     num = 4 - 1                         #num = 3


# agin up to 1
# num = 1
# fact=120
# while(1>0):                             #true
#     fact= 120 * 1                        #factorial = 120
#     num = 1 - 1                         #num = 0
# print("Factorial is: ",fact)