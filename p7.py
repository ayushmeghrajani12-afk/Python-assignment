# Program to find Greatest Common Divisor of two numbers.
#  For example, theGCD of 20 and 28 is 4 and the GCD of 98 and 56 is 14.
num1 = int(input("Enter First Number :"))
num2 = int(input("Enter a Second Number :"))
min_value = min(num1,num2)
for i in range(1,min_value+1):
    if num1%i == 0 and num2%i == 0:
            temp=i

print(f"GCD of {num1} and {num2} : {temp}")

