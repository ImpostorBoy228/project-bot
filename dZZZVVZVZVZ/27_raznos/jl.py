f = open("./5B").readlines()
d=[]
for u in f:
    a=u.strip().split()
    d.append([float(a[0]), float(a[1])])

import math
clusters = []
while d:
    cl=[]
    for k in d:
        if math.dist(d[0], k)<6:
            cl.append(k)
    clusters.append(cl)
    for j in cl:
        d.remove(j)

print([len(x) for x in clusters])

for i in clusters:
    mi=90198
    for t in i:
        acc=0
        for y in i:
            acc+=math.dist(t,y)
        mi=min(mi, acc)
        if mi==acc:
            print(len(i),"  ",  t)
# 187    [6.228084930278008, 8.279048553389899]
a=0
for u in clusters[2]:
    a+=math.dist([6.228084930278008, 8.279048553389899], u)
print("FINAL", a/187)


b=0
for u in clusters[0]:
    b+=math.dist([4.804030803063592, 3.516286984724592], u)
print("FINAL", b/8258)
