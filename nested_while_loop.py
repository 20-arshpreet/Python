# *****
# *****
# *****
# *****
rows=int(input("Enter number of rows: "))
cols=int(input("Enter number of columns: "))
while rows>0:
    c=cols
    while c>0:
        print("*",end="")
        c-=1
    print()    
    rows-=1        