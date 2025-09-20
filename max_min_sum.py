n=int(input("Enter the number of elements: "))
li = []
for i in range(n):
    li.append(int(input("Enter a number: ")))
max_ele = float('-inf')
min_ele = float('inf')
for i in range(n):
    max_ele = max(max_ele, li[i])
    min_ele = min(min_ele, li[i])
print("Max element:", max_ele)
print("Min element:", min_ele)
print("Sum of max and minelements:", max_ele + min_ele)