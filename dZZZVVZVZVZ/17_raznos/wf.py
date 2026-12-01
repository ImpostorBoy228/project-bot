f = open("17var11.txt").readlines()
d=[]
u=0
for s in f:
    a = int(s)
    if s[-2:]=="90":
        u = max(u, a)
    d.append(a)
mi=324242423
c=0
for t in range(len(d)-2):
    o = [d[t], d[t+1], d[t+2]]
    if any(999<x<10000 for x in o) and sum(o)>u:
        c+=1
        mi=min(mi, sum(o))

print(c,mi)
