# Write a Python program to unzip a list of tuples into individual lists.

list_tuple = [(12,21) , (65,56) , (78,87)]
key , value = zip(*list_tuple)
print(key,value)