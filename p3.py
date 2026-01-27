# # Write a Python program to count the occurrences of each word in a givensentence

sentence = "I am at Tops Technologies".lower()
dict1 = {}

for i in sentence:
    dict1[i] = dict1.get(i, 0) + 1

print(dict1)