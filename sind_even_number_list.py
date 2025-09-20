a=[1,2,90,45,7]
found=False
for i in range(len(a)):
    if(a[i]%2==0):
        print(a[i])
        found=True
        break
if found==False:
    print("No even number found")