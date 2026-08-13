num = int(input("Enter the number:"))
temp = num  #store the original value
sum = 0

while num > 0:
    sum = sum + (num%10) * (num%10) * (num%10)
    num = num // 10

if temp == sum:
    print("Number is Armstrong",temp)
else:
    print("Not a Armstrong..")



# Example - 153 , find every single number Queue (1)^3=1 , (5)^3=125 , (3)^3=27 ... then
# 1+125+27 = 153 , it's a armstrong number

# #   DRY RUN
# num = 153
# temp = 153

# while 153 > 0:         # condition is correct then loop start..
#     sum = 0 + 3 * 3 * 3     #   153 % 10 = 3 , 3time repeat so.. multiplication get = 27
#     num = 153 // 10     # 153 / 10 = 15.3 , it's neglate the float value then have, num = 15

# if 153 == 153 :
#     print("Armstrong...")