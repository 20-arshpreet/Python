# print multiplication of all the elements of an integer list
li=[]
l=int(input("Enter the length of list: "))
for i in range(l):
    temp=int(input("Enter a number: "))
    li.append(temp)
mul=1
for i in li:
    mul*=i
print("Multiplication:",mul)
