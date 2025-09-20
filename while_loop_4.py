# correct password is "skillians", ask user for the password untill he/she enters "skillians"
password = "skillians"
user_input = input("Enter the password: ")
while user_input != password:
    user_input = input("Incorrect Password !!! Try again: ")
print("Access Granted!")