# move all zeros of a list to the right
li=[0,1,0,3,12]
len_li=len(li)
i=0
for j in range(len_li):
    if li[j]!=0:
        li[i],li[j]=li[j],li[i]
        i+=1
print(li)        