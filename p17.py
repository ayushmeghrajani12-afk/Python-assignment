# rite a python program using function to find the sum of odd series and even
# series
# Odd series: 12/ 1! +32/ 3! + 52/ 5!+……n
# Even series: 22/ 2! + 42/ 4! + 62/ 6!+……n
flag=1

def factorial(number):
    fact=1
    for i in range(number,0,-1):
        fact = fact * i
    return fact


def odd_series(number,flag):
    if flag == 1:
        sum1=0
        start=12
        fact_start=1
        flag=0
    for i in range(1,number+1,1):
        sum1 = sum1 + (start / factorial(fact_start))
        start+=20
        fact_start+=2
    return sum1

def even_series(number,flag):
    if flag == 1:
        sum1=0
        start=22
        fact_start=2
        flag=0
    for i in range(1,number+1,1):
        sum1 = sum1 + (start / factorial(fact_start))
        start+=20
        fact_start+=2
    return sum1


print("For Odd Series Enter 1 or For Even Series Enter 0")
choose = int(input("Enter :"))
number = int(input("Enter Number (Upto) :"))
if choose == 1:
    print(odd_series(number,flag))
else:
    print(even_series(number,flag))
