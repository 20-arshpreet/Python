# 1 
# 1 2 
# 1 2 3 
# 1 2 3 4 
# 1 2 3 4 5 
# n = int(input("Enter a number: "))
# for i in range(1, n + 1):
#     for j in range(1, i + 1):
#         print(j, end=" ")
#     print()

n = int(input("Enter a number: "))
count=1
# for i in range(1, n + 1):
#     for j in range(1, i + 1):
#         print(count, end=" ")
#         count += 1
#     print()

for i in range(n):
    for j in range(i + 1):
        print(count, end=" ")
        count += 1
    print()

# ******

# *****

# ****

# ***

# **

# *