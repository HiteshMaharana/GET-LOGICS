#   Palindrome of a NAME

# name = input("Enter the word:")

# name2 = name[::-1]     #initialize string and save reverse of 1st string
#                         #[start:stop:step] , -1 for reverse direction
# if(name == name2):
#     print("String is palindrome -",name)
# else:
#     print("String is not palindrome...")

# “madam” — reads the same backward as forward -> madam


#   Palindrome NUMBER


num = int(input("Enter the number:"))
temp = num 

rev =0

while num > 0:
    rev = (rev * 10) + num % 10
    num = num//10

if(rev == temp):
    print("The number is palindrome:",rev)

else:
    print("It's not a palindrome..")
