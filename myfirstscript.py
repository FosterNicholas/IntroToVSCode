# problem #1
# What is mising in the while loop?
# We are mising a way to stop the while loop.
# use a breakpoint in line 6 to debug
x = 1
while x < 10:
    print(x)
    x+=1


# problem #2
# use a breakpoint in line 14 to debug
mylist = list(range(5))
# We would need to change the range in mylist or for x
for x in range(1,5):
    print(f"Run No.:{mylist[x]}")

