# Write a Python program to get a single string from two given strings, separatedbya space and swap the first two characters of each string.

str1=input("Enter the First String :")
str2=input("Enter the Second String :")
first_part_str1 = str1[:2]
first_part_str2 = str2[:2]

str1 = first_part_str2 + str1[2:]
str2 = first_part_str1 + str2[2:]

print(str1,str2,sep="  ")