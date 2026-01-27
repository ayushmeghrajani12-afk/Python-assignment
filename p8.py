# Write a Python program to check whether a list contains a sublist.

list_n = [1,2,3,4,5,6,7,8,9]
sub_list = [2,3]

for i in list_n:
    for j in sub_list:
        if i==j:
            sub_list.remove(j)


if len(sub_list) == 0:
    print("The List Contains the Sub-string")
else:
    print("The String Does Not Conatain Sub-String!")