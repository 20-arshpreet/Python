a = [[1,2,3,4],[5,6,7,8],[9,10,11,12],[13,14,15,16]]
for i in a:
     for j in i:
         print(j, end=" ")
     print()
for i in range(len(a)):
    for j in range(i,len(a[i])):
        if i<j:
         a[j][i],a[i][j]=a[i][j],a[j][i]
print("Transpose of 2D list:")
for i in a:
     for j in i:
         print(j, end=" ")
     print()
