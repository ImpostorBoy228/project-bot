f = open("./9.lool").readlines()
c=0
for u in f:
    a = u.strip().split()
    deez = [int(x) for x in a]
    nuts = []
    for y in deez:
        for x in deez:
            if x==y:    
                nuts.append(x)
    f = []
    deez = sorted(deez)
    for p in deez[1:-1]:
        if p>23:
            f.append(p)
    if len(f)==1 and len(nuts) == 6:
        c+=1
print(c)
