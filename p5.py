# Write a Python program to add 'ing' at the end of a given string (length shouldbeat least 3). 
# If the given string already ends with 'ing' then add 'ly' instead 
# If thestring length of the given string is less than 3, leave it unchanged

str1=input("Enter a String :")
if len(str1)>3:
    if str1.endswith('ing'):
        # str1[-3:] = 'ly'
        str1=str1[:-3] + 'ly'
    else:
        str1=str1[:-3] + 'ing'
print(f"{str1}")