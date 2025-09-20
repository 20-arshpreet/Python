# *

# **

# ***

# ****

# *****
rows = int(input("Enter the number of rows: ")) 
star=1
while rows>0:
      c=star
      while c>0:
          print("*",end="")
          c-=1
      print()    
      star+=1
      rows-=1