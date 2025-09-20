# find Max element from an integer list
li=[]
l=int(input("Enter the length of list: "))
for i in range(l):
    temp=int(input("Enter a number: "))
    li.append(temp)
max_element=li[0]
for i in range(1,l):
    if(li[i]>max_element):
        max_element=li[i]
print("Max element:",max_element)