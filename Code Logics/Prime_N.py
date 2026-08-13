#logic - If the factor is 2 then its a prime
# 13 , ye kon kon se number se divisible hoga like - 1 , 13 . so its a prime 

n=int(input("Enter the number:"))
count = 0 
i=1
while (i<=n):
    if (n%i==0):
        count= count+1
    i=i+1

if(count==2):
    print(n,"is a prime number")
else:
    print(n,"is not a prime number")



# DRY RUN
# n=13
# count = 0
# i=1
# while (i<=n):                       #Condition true
#     if(n%i==0):                     # 13/1 = 13 , correct
#         count= count+1              # its divisible then count = 0+1 = 1, count=1
#     i=i+1                           # i = 1+1 = 2
 
# again its go to the loop 


# i=2
# while (2<=13):
#     if(13%2==0):                    # 13/2 = 6.5 , its not divisible then condition false
#         count= count+1              # its not divisible then count = 1+0 = 1, count=1
#     i=i+1                           # i = 2+1 = 3



# again upto 13
# i=13
# while (13<=13):
#     if(13%13==0):                  # 13/13 = 1 , its divisible then condition true
#         count= count+1             # its divisible then count = 1+1 = 2, count=2
#     i=i+1                          # i = 13+1 = 14
# if(count==2):                                  # count = 2 , condition true
#     print(n,"is a prime number")               # 13 is a prime number