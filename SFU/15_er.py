c = range(135,676)
b = range(290,751)
import functools

@functools.lru_cache(12412)
def check(k,y,x):
    if k>y: return 0
    a = range(k,y)
    if (not(x in b) and (x in c))<=((not(x in a) and (x in c))<=(x in b)):
        return 1
    return 0


dih=[]
for k in range(1000):
    for y in range(1000):
        p=1
        for x in range(max(k,y)+1):
            if not check(k,y,x):
                p=0
        if p:
            dih.append([k,y])
    print(f"💀 💀 💀 CHECKING k: {k}")

print(min([abs(x[1]-x[0]) for x in dih]))
