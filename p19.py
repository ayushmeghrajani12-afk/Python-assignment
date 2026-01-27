# Write a Python function that takes a list and returns a new list with unique
# elements of the first list.

def unique_list():
    list1 = []
    while True:
        print("To Exit from Inserting enter #")
        item = input("Enter :")
        if item == '#':
            break
        list1.append(item)
    list2 = set(list1)
    return list2

print(unique_list())
