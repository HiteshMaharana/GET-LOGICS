#----------- regx use and check the password is valid or not --------------
# import re   #regex use

# pss=input("Enter the password:")

# pattern=r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$#%])[A-Za-z\d@$#%]{8,}$'

#         # ^                  -> start of string
#         # (?=.*[a-z])        -> at least 1 lowercase letter
#         # (?=.*[A-Z])        -> at least 1 uppercase letter
#         # (?=.*\d)           -> at least 1 digit
#         # (?=.*[@$#%])       -> at least 1 special character
#         # [A-Za-z\d@$#%]{8,} -> allowed characters + minimum length 8
#         # $                  -> end of string

# if re.fullmatch(pattern,pss):
#     print("valid password")
# else:
#     print("Not valid")



#--------------------- PAN CARD VERIFY ----------------------
# import re

# pan=input("Enter pan number:")

# pattern =r'^[A-Z]{5}[0-9]{4}[A-Z]$'

# if re.fullmatch(pattern,pan):
#     print("valide")
# else:
#     print("invalide")

# -->ABCDE1234F

# ^           -> start
# [A-Z]{5}    -> 5 uppercase letters
# [0-9]{4}    -> 4 digits
# [A-Z]       -> 1 uppercase letter
# $           -> end





#-------------------------------- indian vehicel number check ---------------------------------

# Rules:    OD02AB1234 (example)
# First 2 letters → State Code (OD, DL, MH, etc.)
# Next 2 digits → RTO code
# Next 1–2 letters → Series
# Last 4 digits → Vehicle number

# import re

# vehicle= input("Enter vehicle number:")

# pattern = r'^[A-Z]{2}[0-9]{2}[A-Z]{1,2}[0-9]{4}$'

# if re.fullmatch(pattern,vehicle):
#     print("Valide number")
# else:
#     print("invalide")



#----------------- extract all phone numbers from the given text using regression ------------------------------
# Assumption (common formats):
# 10 digit numbers → 9876543210
# With space → 98765 43210
# With dash → 98765-43210

# import re

# phone=input("Enter number:")


# pattern = r'^\b\d{10}\b|\b\d{5}\b'

# numbers=re.findall(pattern,phone)

# if numbers:
#     print("Phone number found:")
#     for num in numbers:
#         print(num)

# else:
#     print("Number not found")


        # \b            -> word boundary (proper number detect karne ke liye)
        # \d{10}        -> 10 continuous digits
        # |             -> OR condition
        # \d{5}[- ]\d{5} -> 5 digits + (space ya dash) + 5 digits
        # \b            -> end boundary




#--------------------------------- words string with capital letter using regression -------------------------------------

# \b            -> word boundary
# [A-Z]         -> first letter must be capital
# [a-zA-Z]*     -> baaki letters (0 ya more)
# \b            -> end boundary

# import re

# mss=input("Enter message:")

# pattern=r'\b[A-Z][a-zA-Z]*\b'

# words=re.findall(pattern,mss)

# if words:
#     print("The message starting with Capital letter")
#     for w in words:
#         print(w)
# else:
#     print("Not start with capital letter.")



#     \b            -> word boundary
# [A-Z]         -> first letter must be capital
# [a-zA-Z]*     -> baaki letters (0 ya more)
# \b            -> end boundary



# #----------------------------------- check the words contain more than 5 letters or not ---------------------------
# import re 

# mss= input("Enter message:")

# pattern = r'\b[a-z]{6,}\b'

# words= re.findall(pattern,mss)

# if words:
#     print("Its conatain more than five letters.")
#     for w in words:
#         print(w)
# else:
    # print("Not conatin more than 5")



#     \b              -> word boundary
# [a-zA-Z]{6,}    -> at least 6 letters (means >5 letters)
# \b              -> end boundary




#---------------------- word contain 'z' not at the start or end in a given paragraph ------------------------------------
# import re

# mess=input("Enter message:")

# pattern=r'\b[a-zA-Z]+z[a-zA-Z]+\b'

# words=re.findall(pattern,mess)

# if words:
#     print("The word contain z on center.")
#     for w in words:
#         print(w)
# else:
#     print("The word congain 'z' on start and last.")



# \b                -> word boundary
# [a-zA-Z]+         -> at least 1 letter before 'z'
# z                 -> 'z' must be present
# [a-zA-Z]+         -> at least 1 letter after 'z'
# \b                -> end boundary



#--------------------------------match the string contain only uppercase and lowercase along with number and undescore----------------
# import re

# str=input("Enter the string:")

# pattern =r'^[A-Za-z0-9]+$'

# if re.fullmatch(pattern,str):
#     print("valide")
# else:
#     print("Not valide")



    # ^               -> start of string
    # [A-Za-z0-9_]    -> allowed characters:
    #                    A-Z (uppercase)
    #                    a-z (lowercase)
    #                    0-9 (digits)
    #                    _ (underscore)
    # +               -> one or more characters
    # $               -> end of string



#------------------search for number of length btw 1 to 3 in string and print --------------------------------------
# import re

# str=input("Enter data:")

# pattern=r'\b\d{1,3}\b'

# words=re.findall(pattern,str)

# print("the number of lenght btw 1 to 3:")
# for i in words:
#     print(i)


# ->Data: 7 45 123 6789 56 999 1000




#-----------------------------------search string on a given string and print location of the occurance---------------------------
# import re

# str=input("Enter string:")
# search=input("Enter string to search:")

# check=re.finditer(search,str)

# found = False

# for c in check:
#     print("found at position:",c.start())
#     found=True

# if not found:
#     print("word not found.")



#------------------------ convert a date given in year-month-date to date-month-year format ---------------------

import re

date = input("Enter yyyy-mm-dd:")

pattern=r'(\d{4})-(\d{2})-(\d{2})'
# pattern define:
# (\d{4}) -> year (4 digits)
# (\d{2}) -> month (2 digits)
# (\d{2}) -> day (2 digits)


newDate= re.sub(pattern, r'\3-\2-\1',date)
# re.sub() use karke format change kar rahe hain
# \3 -> day, \2 -> month, \1 -> year

print("Converted is:",newDate)