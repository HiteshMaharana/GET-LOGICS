#------------------------------------ check the value is present or not in list using 'lambda' function ---------------------
# l=list(map(int,input("enter num:").split()))
# v=int(input("enter number for check:"))

# s=lambda x,l :"value is present" if x in l else "not present"
# print(s(v,l))



#-------------------------------- fibbonacii series usign 'lambda' ------------------------
# n=int(input("Enter number:"))
# fibbo=lambda n : 0 if n==0 else 1 if n==1 else fibbo(n-1)+fibbo(n-2)

# print("Fibbonacci series is :")
# for i in range(n):
#     print(fibbo(i),end=" ")



#----------------------------------- insertion using 2 array ----------------------------
# l=list(map(int,input("Enter 1st list:").split()))
# l2=list(map(int,input("Enter 2nd list:").split()))

# s=set(l)
# s2=set(l2)

# i= lambda s,s2: list(s&s2) if s&s2 else "no common" 
# print("Insertion is :",i(s,s2))




#----------------- list of tuple , use filter function to extract cities with population grater than 1000000 ------

# l=eval(input("Enter a list of tuple:"))
# s=list(filter(lambda x : x[1]>1000000,l))
# for i in s:
#     print(i[0],end=" ")



# #----------------------------- sum of Prime number from list, using filter and reduce function ------------------
# import functools
# l=list(map(int,input("Enter the number:").split()))
# def prime(x):
#     count=0
#     for i in range(1,x+1):
#         if x%i ==0:
#             count+=1
#     if count ==2:
#         return x

# s=list(filter(prime,l))
# def sum(*n):
#     summ=0
#     for i in s:
#         summ=summ+1
#     return summ
# l1=functools.reduce(summ,l)
# print("Prime number is:",s)
# print("Sum of all prime number:",l1)





#------------------ recursive number take & check its perfect or not --------------------------------------------
# def perfect(n,i=1,total=0):
#     if n>i:
#         if n%i==0:
#             total+=i

#         return perfect(n,i+1,total)
    
#     else:
#         return total
    
# n=int(input("Enter number:"))
# p=perfect(n)
# if n%p==0:
#     print("perfect number")
# else:
#     print("Not perfect")