# check if the list provided by the user is palindrome or not, if it is a palindrome then print "Yes" else print "No"
n=int(input("Enter the length of list: "))
a=[]
for i in range(n):
    temp=int(input())
    a.append(temp)

length=len(a)
for i in range(length//2):
    if a[i]!=a[length-i-1]:
        print("NO")
        break
    i+=1
else:
    print("YES")
