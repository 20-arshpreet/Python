# write a function to check if a string is palindrome or not, it will return a string either "YES" or "NO"
def ispalindrome(s):
    i,j=0,len(s)-1
    while i<j:
        if s[i]!=s[j]:
            return "NO"
        i+=1
        j-=1
    return "YES"
s=input("Enter a string: ")
print("Is string palindrome?",ispalindrome(s))