name = input("Enter a string:")

for ch in name:          #its for non-repeating char
    if name.count(ch) == 1:
        print("The non-repeating char is:",ch)


for ch in name:
    if name.count(ch) > 1:
        print("The repeating charecter is :",ch)


# Example for string “swiss”:
# Non-repeating characters are ‘w’ and ‘i’, since ‘s’ repeats.


#DRY RUN
# name = swiss
# for ch in swiss:
#     if swiss.count(swiss) == 1:     # this logic use "count" - means one-one single charecter check index wise
#         print("The non-repeatung char is:",ch)# then is the single char repeat 2 time then its not add on the non-repeat char list


# if the ch > 1 then its - Repeating char...