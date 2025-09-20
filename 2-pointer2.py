li=[1,3,4,4,5,6,8,9]
i=0
j=len(li)-1
while i<j:
    li[i],li[j]=li[j],li[i]
    i+=1
    j-=1
print(li)    