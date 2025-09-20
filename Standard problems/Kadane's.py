li=[-2,1,-3,4,2,2,1,-5,4]
sum=0
max_sum=-1
for i in range(0, len(li)):
  sum += li[i]
  if sum < 0:
    sum = 0
  if sum > max_sum:
    max_sum = sum
print(max_sum)