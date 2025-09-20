# check if a number is in between 1 and 90 without using any logical operator
num=int(input("Enter a number: "))
if num>=1:
    if num<=90:
        print(f"{num} is between 1 and 90")
    else:
        print(f"{num} is greater than 90 and not in range!!!")
else:
    print(f"{num} is less than 1 and not in range!!!")