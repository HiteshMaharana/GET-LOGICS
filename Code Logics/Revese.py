num = int(input("Enter a number:"))
temp = num # store the value
rev =0

while num> 0:
    remainder = num %10 
    rev = (rev * 10) + remainder
    num = num // 10

print("The given number is:" , temp , "& The reversed number is:",rev)



# DRY RUN
# input or num- 23

# temp = 23
# rev =0

# while 23 >0         corect then loop start..
#     remainder = 23 % 10         remainer = 3
#     rev = (0 * 10) + 3          rev = 0 + 3 = 3
#     num = 23 // 10              num = 23/10 = 2.3 , and it's don't store the float value jo the .3 value will neglate

# then again get to the loop , values we have : num = 2 , rev= 3, remainer =3

# while 2  > 0        corect the loop start..
#     remainer = 2 % 10       remainer = 2
#     rev =( 3 * 10 ) + 2     rev = 30+2 = 32
#     num = 2 // 10           num = 2/10 = 0.2 , num = 0


# again loop , while 0>0 ... condition will fail so stop....

