# Write a Python program to find the first appearance of the substring 'not' and'poor' from a given string, 
# if 'not' follows the 'poor', replace the whole 'not'...'poor' substring with 'good'
# . Return the resulting string
not_found = 1
poor_found = 1

str1 = input("Enter a String :").lower()
str2=str1.split()

try :
    not_found = str2.index("not")
    poor_found = str2.index("poor")

except :
    raise ValueError("Invalid Sentence Type in this current Situation!")
    exit()


str3=""
str4=""
for i in range(not_found,poor_found+1,1):
    str3 = str3 + str2[i] + " "

for i in str2:
    str4 = str4 + i + " "

print(f"String Before Replacing :{str4}")
str4 = str4.replace(str3," good ")
print(f"String After Replacing : {str4}")

