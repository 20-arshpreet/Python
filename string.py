# take string list input from user, and make a new string from them with comma saperated



# Eg: ["a","hj","kl"] => "a,hj,kl"
n=int(input("Enter the number of elements: "))
li = []
for i in range(n):
    li.append(input("Enter a string: "))
st=','.join(li)
# for i in range(n-1):
#     st=st+li[i]+','
# st=st+li[n-1]
print("Resulting string:", st)
