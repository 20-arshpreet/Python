# take user integer input, create a function which returns sum of all digits of that number.
#153
def sum_of_digits(num):
    total=0
    while num>0:
        d=num%10
        total+=d
        num=num//10
    return total
n=int(input("Enter a number: "))
print("Sum of digits is:",sum_of_digits(n))
        