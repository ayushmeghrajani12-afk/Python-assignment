# Python Program to Find Factorial of Number Using Recursion

def factorial(number):
    fact=1
    if number == 2: return fact
    fact = factorial(number) * factorial(number-1)

number = int(input("Enter a Number :"))
print(factorial(number))