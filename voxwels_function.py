# create a function which calculates number of vowels in a string
def num_of_voxwels(s):
    count=0
    for i in s:
        if i in 'aeiouAEIOU':
            count+=1
    return count
s=input("Enter a string: ")
print("Number of voxwels in ",s," is:",num_of_voxwels(s))