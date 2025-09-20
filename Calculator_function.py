# create a calculator function which takes two integer and one operator, and returns accordingly.
def calculate(a,b,op):
    if op=='+':
        return a+b
    elif op=='-':
        return a-b
    elif op=='*':
        return a*b
    elif op=='/':
        if b!=0:
            return a/b
        else:
            return "Error: Division by zero"
    elif op=='//':
        if b!=0:
            return a//b
        else:
            return "Error: Division by zero"
    elif op=='%':
        if b!=0:
            return a%b    
        else:
            print("Error: Division by zero")
    elif op=='**':
        return a**b
        
    else:
        return "Error: Invalid operator"
a=int(input("Enter first number: "))
b=int(input("Enter second number: "))    
op=input("Enter operator: ")
print("Result:",calculate(a,b,op))