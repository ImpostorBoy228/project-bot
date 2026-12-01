f = open("26var09.txt").readlines()
d=[]
for s in f:
    a = [int(x) for x in s.strip().split()]
    if len(a)==1:
        continue
    d.append(a)
d = sorted(d, key=lambda x: x[1])

p=[]
for u in range(len(d)):
    if not p:
        p.append(d[u])
        continue
    if p[-1][1]<=d[u][0]:
        p.append(d[u])

print(len(p), p[-1][0]-p[-2][1])
