# write a function to check if a number is prime or not
def is_prime(n):
    if n<=1:
        print(n,"is not a prime number")
    else:
        for i in range(2,n): # can also use int(n**0.5)+1 for better performance
            if n%i==0:
                print(n,"is not a prime number")
                break
        else:
            print(n,"is a prime number")
is_prime(50)            