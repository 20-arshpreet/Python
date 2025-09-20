#Given an array of N integers, write a program to return an element that occurs more than N/2 times in the given array. You may consider that such an element always exists in the array.
def majority_element(nums):
    count=0
    cE=None
    for i in nums:
        if count==0:
            cE=i
        if i==cE:
            count+=1
        else:
            count-=1
    return cE
print(majority_element([3,2,3]))
    