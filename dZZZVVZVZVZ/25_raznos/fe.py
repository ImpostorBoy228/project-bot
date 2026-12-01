import fnmatch
for i in range(10**5,10**8):
    if fnmatch.fnmatch(str(i),"?19*8?3") and i%5171==0:
        print(i, i//5171)
