f = open("27var11B.txt").readlines()
d=[]
for s in f:
    a = [float(x) for x in s.strip().split()]
    d.append(a)


clusters=[]
import math
while d:
    cl=[]
    for u in d:
        if math.dist(d[0],u)<8:
            cl.append(u)
    for i in cl:
        d.remove(i)
    clusters.append(cl)
print([len(x) for x in clusters])

ce=[]
ma=0
for u in clusters:
    mi=142341423
    for i in u:
        su=0
        for k in u:
            su+=math.dist(i,k)
            ma=max(ma, math.dist(i,k))
        mi=min(mi,su)
        if mi==su:
            c=i
    ce.append(c)
print(ce)
print("A1: ", 10_000*math.dist(ce[0],ce[1]))
print("A2: ", 10_000*ma)
print("B1: ", min([len(x) for x in clusters if len(x)>10]))
print("B2: ", max([len(x) for x in clusters]))
