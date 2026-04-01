from fnmatch import *
for x in range(9341, 10**9, 9341):
    if fnmatch(str(x), "6?1*89*3"):
        print(x)