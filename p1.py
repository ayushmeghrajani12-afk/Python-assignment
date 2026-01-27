# 1. Write a python program to sum of the first n positive integers.
sum=0
number=int(input("Please Enter a Positive Number :"))

if number<=0:
    print("Please enter a valid Positive Number!")
else:
    for i in range(1,number+1):
        sum+=i
    print(f"Sum upto {number} is {sum}")