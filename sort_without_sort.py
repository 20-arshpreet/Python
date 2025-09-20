# sort the list in increasing order without using sort function
n = int(input("Enter the number of elements: "))
li = []
for i in range(n):
    li.append(int(input("Enter a number: ")))
print(li)
# for i in range(n):
#     op=False
#     for j in range(i+1,n):
#         if li[i] > li[j]:
#             li[i], li[j] = li[j], li[i]
#             op=True
#     if not op:
#         break

for i in range(n):
    min_idx = i
    for j in range(i+1,n):
        if li[min_idx] > li[j]:
            min_idx = j
    li[i], li[min_idx] = li[min_idx], li[i]
print("Sorted list:", li)