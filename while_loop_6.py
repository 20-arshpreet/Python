# correct password is "skillians", ask user for the password untill he/she enters "skillians"
count = 3
password = "skillians"
user_input = input("Enter the password: ")
# while count > 1:
#     if user_input != password:
#         count -= 1
#         user_input = input("Incorrect Password !!! Try again: ")
#     else:
#         print("Access Granted!")
#         break
while user_input != password and count > 1:
    count -= 1
    user_input = input(f"Incorrect Password !!! You have {count} attempts left. Try again: ")
if user_input == password:
    print("Access Granted!")
else:
    print("Access Denied! No attempts left.")