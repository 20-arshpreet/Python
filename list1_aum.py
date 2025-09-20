li=[]
l=int(input("Enter the length of list: "))
for i in range(l):
    temp=int(input("Enter a number: "))
    li.append(temp)
print(li)
sum=0
for i in li:
    sum+=i
print("Sum:",sum)