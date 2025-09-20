# create a recursive function find sum of elements of a list
def sumList(li):
    if(len(li)==0):
        return 0
    return li[0]+sumList(li[1:])
print(sumList([1,2,3,4,5]))