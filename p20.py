# Problem Statement : Password Generator
# Make a program to generate a strong password using the input given by theuser.
#  To generate a password, randomly take some words from the user input andtheninclude numbers,
#  special characters and capital letters to generate the password.
#  Also, keep a check that password length is more than 8 characters.
#  Note: Include Exception handling wherever required. Also, make a ‘User’ classand store the details like user id,
#  name and password of each user as a tuple.
# 33-47, 58-64, 91-96, 123-126

class User:
    name = input("Enter Your Name :")
    user_id = int(input("Enter Your User ID :"))
    user_tuple = (name,user_id)
    print(user_tuple) 




def to_check_specialCharacters(password):
    for i in password:
        if ((i) >= '!' and (i) <= '/') or ((i) >= ':' and (i) <= '@') or ((i) >= '[' and (i) <= '`') or ((i) >= '{' and (i) <= '~'):
            return True
    return False
def to_check_cpaitalCharacter(password):
    for i in password:
        if (i >= 'A' and i <= 'Z') :
            return True
    return False

def to_check_number(password):
    for i in password:
        if i.isdigit() :
            return True
    return False


try:
    password = input("The Password Should Include Special Characters and Capital Letters\nEnter Desired Password:")
    if not to_check_number(password) :
        raise ValueError("The Password does not contain a Number")
    if not to_check_specialCharacters(password):
        raise ValueError("The Password does not contain a special charcter")
    if not to_check_cpaitalCharacter(password):
        raise ValueError("The Password Does Not contain a Capital charcter")
    if len(password) < 9 :
        raise ValueError("The Password Does Not contain Length of 8 characters")

except ValueError as e :
    print(f"An exception occurred: {e}")


obj1 = User()