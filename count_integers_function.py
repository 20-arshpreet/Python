# count the number of occurences of every integer in a integer sorted list



# [1,1,1,2,2,3,4,4,4,4,4,5] ->Input

# Output:

# 1 3

# 2 2

# 3 1

# 4 5

# 5 1
def count_integers(li):
    count=1
    for i in range(1,len(li)):
      if(li[i]==li[i-1]):
        count+=1
      else:
          print(li[i-1],count)
          count=1
    print(li[-1],count)
li=[1,1,1,2,2,3,4,4,4,4,4,5]
count_integers(li)
    