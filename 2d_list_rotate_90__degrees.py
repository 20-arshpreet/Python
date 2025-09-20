li=[
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
n = len(li)
for i in range(n):
    for j in range(i, n):
        if i != j: # i<j can allso be used
            li[i][j], li[j][i] = li[j][i], li[i][j]
for i in range(n):
    for j in range(n // 2):
        li[i][j], li[i][n - j - 1] = li[i][n - j - 1], li[i][j]
for i in li:
    print(i)
