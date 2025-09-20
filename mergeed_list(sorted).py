# create a function which returns merged sorted list of two sorted listed.
def merge_sorted_list(l1,l2):
    i,j=0,0
    merge_list=[]
    while i<len(l1) and j<len(l2):
        if(l1[i]<l2[j]):
            merge_list.append(l1[i])
            i+=1
        else:
            merge_list.append(l2[j])
            j+=1
    while i<len(l1):  #merge_list.extend(l1[i:]) can also be used
        merge_list.append(l1[i])
        i+=1
    while j<len(l2):  #merge_list.extend(l2[j:]) can also be used
        merge_list.append(l2[j])
        j+=1    
                
    return merge_list
l1=[1,3,5,7,9]
l2=[2,4,6,8,10]
print("Merged sorted list is: ",merge_sorted_list(l1,l2))