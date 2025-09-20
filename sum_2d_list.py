# print sum of these lists
a = [[1,2,3,4],[5,6,7,8],[9,10,11,12],[13,14,15,16]]

b = [[1,2,31,4],[15,6,71,8],[19,10,111,12],[131,14,115,16]]
c=[]
for i in range(len(a)):
    row_sum=[]
    for j in range(len(a[i])):
        row_sum.append(a[i][j]+b[i][j])
    c.append(row_sum)
print("Sum of 2D lists:", c)