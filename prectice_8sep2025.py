# calculate max container with water
# heights are saperated by 1 unit, described by a list and having neg. width. Calculate maximum area trapped b/w any two heights.
li=[-1,8,6,2,5,4,8,3,7]
left=0
right=len(li)-1
max_area=0
while left<right:
    current_area=min(li[left],li[right])*(right-left)
    max_area=max(max_area,current_area)
    if(li[left]<li[right]):
        left+=1
    else:
        right-=1
print(max_area)
# Time complexity O(n)        