f = open("27var09B.txt").readlines()
d=[]
for s in f:
    a = [float(x) for x in s.strip().split()]
    d.append(a)

def dist(o,d):
    return ( (o[0]-d[0])**2 + (o[1]-d[1])**2 )**0.5

clusters=[]
for _ in range(3):
    fi = d[0]
    cl=[]
    for g in d:
        if dist(g,fi)<1:
            cl.append(g)
    for u in cl:
        d.remove(u)
    clusters.append(cl)
    
print(len(clusters), [len(x) for x in clusters])

ce=[]
for c in clusters:
    o=3453777
    for i in c:
        su=0
        for u in c:
            su+=dist(i,u)
        o=min(su,o)
        if o == su:
            mik=i
    ce.append(mik)

for u in range(len(ce)):
    mi=2422424
    for p in clusters[u]:
        if dist(ce[u], p)!=0: mi=min(mi,dist(ce[u], p))
    #print(mi)

print(sum([x[0] for x in ce])/3)
print(sum([x[1] for x in ce])/3)
