# create a recursive function to check if a string is palindromic or not

def palindrome(s):
    if(len(s)<=1):
        return True
    if(s[0]!=s[-1]):
        return False
    return palindrome(s[1:-1])
print(palindrome("racecar"))
print(palindrome("hello"))