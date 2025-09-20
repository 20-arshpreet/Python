def factorial(n):
    i=1
    fact=1
    while i<=n:
        fact=fact*i
        i+=1
    return fact
print("Factorial of 5 is:",factorial(5))