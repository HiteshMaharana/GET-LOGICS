n = int(input("Enter a number:"))
sum =0
for val in range(1,n):
    if (n % val == 0):
        sum = sum + val

if(sum == n):
    print("The number is a perfect number !", n)

else:
    print("The number is not a perfect number !",n)


# Is 28 a perfect number?
# The divisors of 28 are 1, 2, 4, 7, 14.
# Sum of divisors: 1 + 2 + 4 + 7 + 14 = 28, so 28 is a perfect number.
# The number is divisible and also when we sum is its return the same value that we give the input , like - 28



# DRY RUN

# n = 28
# sum =0 
# for val in range(1,28):         1 to 28 upto the loop start..
#     if(28 % 1 == 0)             val = 1 , 28 % 1 = 0 its correct so..
#     sum = 0 + 1

# ~its goes upto 28 

# n = 28
# sum = 0
# for val in range(1,28):
#     if (28 % 28 ==0 )           val = 28 , 28 % 28 = 0 its corret , then the loops get STOP..
#     sum = 28

# if (28 == 28):                  The condition is correct..
#     print("The number is perfect number...")