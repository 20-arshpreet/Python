def reverse_list(lst):
    n=len(lst)
    for i in range(n//2):
        lst[i],lst[n-i-1]=lst[n-i-1],lst[i]
    return lst
n=int(input("Enter number of elements: "))
lst=[]
for i in range(n):
    elem=int(input("Enter element: "))
    lst.append(elem)
print("Original list:",lst)    
reversed_lst=reverse_list(lst)
print("Reversed list:",reversed_lst)