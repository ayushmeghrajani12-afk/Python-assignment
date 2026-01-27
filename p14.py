# Write a Python program to find the highest 3 values in a dictionary.

dict_numbers = {45 : 54, 98 : 89, 56 : 65, 75 : 57}

values = sorted(dict_numbers.values())

for i in range(-3,0,1):
    print(f"Values : {values[i]} ")

