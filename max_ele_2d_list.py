li=[
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
max_ele = li[0][0]
for i in li:
    for j in i:
        if j > max_ele:
            max_ele = j
print(max_ele)