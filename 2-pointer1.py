# you are given a sorted list, and a target (integer) value.

# you need to check if any pair in this list sums to target.
li=[1,3,4,4,5,6,8,9]
target_sum=20
n=len(li)
i=0
j=n-1
while i<j:
    current_sum=li[i]+li[j]
    if(current_sum==target_sum):
        print("Pair found",li[i],li[j])
        break
    elif current_sum<target_sum:
        i+=1
    else:
        j-=1
if i>=j:
    print("Pair not found")      