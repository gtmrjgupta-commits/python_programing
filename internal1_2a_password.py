password="123"
user_input=""

while user_input != password :
    user_input=input("Enter the password :")

    if user_input != password :
        print("Incorrect password try again !!! ")
    else :
         print("Access granted")
