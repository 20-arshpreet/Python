# check if a string is palindrome using two point
s="madam"
i=0
j=len(s)-1
while(i<j):
    if(s[j]!=s[j]):
        print("NO")
        break
    i+=1
    j-=1
if(i>=j):
    print("YES")