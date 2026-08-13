num1 = int(input("Enter first number:"))
num2 = int(input("Enter second number:"))

def gcdFunc(num1,num2):
    if num1>num2:
        small = num2
    else:
        small = num1
    
    for i in range(1,small+1):
        if(num1 % i ==0 ) and (num2 % i == 0):
            gcd = i
    print("GCD of two Number:",gcd)

gcdFunc(num1,num2)

# Example: Find GCD of 36 and 60:
# The common divisors of 36 and 60 are 1, 2, 3, 4, 6, 9, 12, 18, 36 and 1, 2, 3, 4, 5, 6, 10, 12, 15, 20, 30, 60.
# The largest common divisor is 12.
