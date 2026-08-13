#-------------------------- 2 list enter and combine them and put on the list ----------------------
# str = input("Enter the first list: ")
# str2 = input("Enter the second list: ")
# l=[]
# for i in range(len(str)):
#     l.append(str[i])
#     l.append(str2[i])
# print("Combined list: ",l)


#----------------------------enter 10 element & increase odd value by 5 without using list comprehension----------------------
# l=list(eval(input("Enter the list: ")))   # eval-> matlab user input ko list me convert kar dega , [1,2,3,4,5,6,7,8,9,10]
# l=list(map(int,input("Enter the list: ").split()))   # map-> matlab user input ko 'int' me convert kar dega , [1,2,3,4,5,6,7,8,9,10]
#                                                     #split-> matlab user input ko 'list' me convert kar dega , [1,2,3,4,5,6,7,8,9,10]
# k=[]
# for i in l:
#     if i%2 ==1:
#         i=i+5
#     k.append(i)
# print("List after increasing odd value by 5: ",k)



#------------------------ remove all duplicate from list ----------------------
# str= input("Enter the string: ")
# words = str.split(' ')      # mahabharat and kurukshetra => ['mahabharat', 'and', 'kurukshetra']
# l=[]

# for i in words:
#     if i not in l:          # l[] is empty
#         l.append(i)       # l[] = ['mahabharat']

# print("string after removing duplicate: ",l)
# for j in l:
#     print(j,end=' ')
                            #or

# l= list(eval(input("Enter the list: ")))
# lis=[]
# for i in l:
#     if i not in lis:
#         lis.append(i)
# print("List after removing duplicate: ",lis)




#------------------------------ on list 10 integer and check its divisible by 3,6,9 or not ----------------------
# l= list(eval(input("Enter the list:"))))
# l= list(map(int,input("Enter the list: ").split()))
# k=[]
# count=0

# for i in l:
#     if i%3 ==0 and i%6==0 and i%9==0:
#         count +=1
#         k.append(i)
#         print(i,"is divisible by 3,6 and 9")
#     else:
#         print(i,"is not divisible by 3,6 and 9")
    

# if k>=0:
#     print("Total number of element divisible by 3,6 and 9: ",count)
# else:
#     print("No element is divisible by 3,6 and 9..")






#---------------- list 10 interger enter & replace value which is divisible by 5 with new value as squeare of previous value ------------
# # num=list(eval(input("Enter the list:")))
# num = list(map(int,input("Enter the number:").split()))
# l=[]

# for i in num:
#     if i % 5 ==0:
#         i=i**2
#     l.append(i)

# print("After replace list:",l)



# #--------------------- sum & average number of list ----------------------------------------
# # num= list(map(int,input("Enter the num:").split()))

# l=list(eval(input("Enter number:")))
# sum=0
# k=len(l)

# for i in l:
#     sum=sum+1

# avg=sum/k
# print("Sum :",sum)
# print("Avg:",avg)