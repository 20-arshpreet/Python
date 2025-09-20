# print multiplication of numbers from 1 to n.
n=int(input("Enter a number: "))
i=1
while i<=n:
    j=1
    print(f"Multiplication table for {i}:")
    while j <= 10:
        print(f" {i} * {j} = {i * j}")
        j+=1
    i+=1