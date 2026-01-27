# Write a Python program to sort a dictionary (ascending /descending) by value. 

dict1 = {31 : 1 , 1 : 7 , 6 : 6}

sorted_dict=dict(sorted(dict1.items(), key=lambda item: item[1],reverse=True))
print(sorted_dict)