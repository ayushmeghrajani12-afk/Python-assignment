# Counting the frequencies in a list using a dictionary in Python. Input : [1, 1, 1, 5, 5, 3, 1, 3, 3, 1,4, 4, 4, 2, 2, 2, 2]
# Expected output : 1 : 5 , 2

list_numbers  = [1, 1, 1, 5, 5, 3, 1, 3, 3, 1,4, 4, 4, 2, 2, 2, 2]

dictionary = {}

for items in list_numbers:
    if items in dictionary:
        dictionary[items]+=1
    else:
        dictionary[items]=1

print(dictionary)