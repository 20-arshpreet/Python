li=[1,2,1,3,6,2,4,5,4,6,7,7]
li2=[]
for i in li:
    if i not in li2:
        li2.append(i)
print(li2)