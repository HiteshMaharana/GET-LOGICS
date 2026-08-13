#------------ enter string and reverse its then print the number of vowel and consonant ----------
# char=input("enter the string: ")
# l=[]

# for i in char:
#     l.append(i)

# l.reverse()
# print("reversed string: ",l)

# v=0
# c=0
# for j in char:
#     if j in "aeiouAEIOU":
#         v+=1
#     else:
#         c+=1
# print("number of vowel: ",v)
# print("number of consonant: ",c)


#------------------------ Even lenght words in a string ----------------------
# str = input("enter the string: ")
# words = str.split(' ')     # split the string into words , krishna is suprime => ['krishna', 'is', 'suprime']
# count=0
# print("words in the string: ",words)
# for i in words:
#     if len(i) % 2 ==0:
#         count+=1
#     else:
#         continue
# print("number of even length words: ",count)



#-------------------------------- write program , check its palindrome or not -------------------------------
# str = input("Enter the string:")

# if str== str[::-1]:
#     print("String is palindrome :",str)
# else:
#     print("String is not palindrome..")


# # -------- check number is palindrome or not ------
# num = int(input("Enter the number:"))

# temp=num
# rev=0

# while num>0:
#     rev=(rev*10)+ ( num %10)
#     num = num//10

# if (temp ==rev ):
#     print("The number is palindrome:",rev)
# else:
#     print("The number is not palindrome..")


#------------------------------- Remove duplicate from string ----------------------
# str= input("Enter the string: ")
# words = str.split(' ')      # mahabharat and kurukshetra => ['mahabharat', 'and', 'kurukshetra']
# l=[]

# for i in words:
#     if i not in l:          # l[] is empty
#         l.append(i)       # l[] = ['mahabharat']

# print("string after removing duplicate: ",l)
# for j in l:
#     print(j,end=' ')




#---------------------------- Print the char at odd location -----------------------
# str =input("Enter the string: ")
# l=list(str)     # convert string into list , ['k', 'r', 'i', 's', 'h', 'n', 'a'] 
# for i in range(0,len(l)):
#     if i % 2 != 0:
#         print(str[i])



#--------------------------- Use all change case mathod in string ----------------------
# str = input("Enter the string: ")
# print("lower case: ",str.lower())
# print("upper case: ",str.upper())
# print("title case: ",str.title())
# print("swap case: ",str.swapcase())
# print("capitalize case: ",str.capitalize())
# print("casefold case: ",str.casefold()) #matlab ye lower case ki tarah hi hota hai but ye zyada aggressive hota hai lower case karne me , ye german language ke liye use hota hai jisme capital letter "ß" ko lower case me convert karne ke liye "ss" use hota hai , aur casefold method me "ß" ko "ss" me convert kar deta hai , jabki lower method me "ß" ko "ß" hi rakhta hai
# print("center case: ",str.center(50,'*'))   # center the string and fill the empty space with * , 50 is the total width of the string after centering




