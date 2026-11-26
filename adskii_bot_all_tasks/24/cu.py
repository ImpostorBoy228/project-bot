f = open("24_8166.txt").readline()
c = 0
m = 0
for i in range(len(f)-1):
    p = [f[i], f[i+1]]
    m = max(m, c)
    if all(x in "ABC" for x in p):
        c+=1
    else:
        c=0

print(m)
