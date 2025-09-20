row=3
col=4
a=[]
while row>0:
    temp=[]
    col1=col
    while col1>0:
        temp.append(int(input("Enter element: ")))
        col1-=1
    a.append(temp)
    row-=1  
for i in a:
     for j in i:
         print(j, end=" ")
     print()