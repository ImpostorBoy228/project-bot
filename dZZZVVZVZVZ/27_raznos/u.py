f = open("27_.txt")

def energy(m, vx, vy):
    return 0.5*m*(vx**2 + vy**2)

import math

d=[]
for u in f:
    d.append([x for x in u.strip().split()])
k = []
while d:
    cl=[]
    e = energy(float(d[0][4]), float(d[0][2]), float(d[0][3]))
    for i in d:
        e2 = energy(float(i[4]), float(i[2]), float(i[3]))
        if abs(e-e2)<2:
            cl.append(i)
    k.append(cl)
    for i in cl:
        d.remove(i)

print([len(x) for x in k])

for u in k:
    ma = 0
    for o in u:
        if o[-1] == "II":
            for p in u:
                if p[-1] == "II":
                    ma = max(ma, math.dist([float(o[0]), float(o[1])],[float(p[0]), float(p[1])] ))
    print(ma)

ce=[]
for u in k:
    mi = 2309850223
    mip = []
    for p in u:
        su = 0
        for o in u:
            if p==o: continue
            su += math.dist( [float(o[0]), float(o[1])],[float(p[0]), float(p[1])] )
        mi = min(mi, su)
        if mi == su:
            mip.append(p)
    ce.append(mip[-1])

print("=====")
for i in ce:
    e = energy(float(i[4]), float(i[2]), float(i[3]))
    print(e)
