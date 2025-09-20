# print all the numbers from 1 to n which are divisible by 5 and 3
n=int(input("Enter the number: "))
for i in range (1,n+1):
    if i%3==0 and i%5==0:
        print(i)