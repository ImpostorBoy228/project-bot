f = open("26_2362.txt").readlines() # 1000 500
n,s = f[1].strip().split() # понадобится тольок s
goods=[]
for s in f:
    a = [int(x) for x in s.strip().split()]
    if a[0]==1000 and a[1]==500:
        continue
    goods.append(a[0])
goods = sorted(set(goods))
vals=[]
for g in goods:
    v=[]
    for s in f:
        a = [int(x) for x in s.strip().split()]
        if a[0]==1000 and a[1]==500:
            continue
        if a[0]==g:
            v.append(a[1])
    v = sorted(v, reverse=True)
    vals.append(v)
if len(vals)!=len(goods):
    print("CRITICAL WARNING")
kup=[]
for i in range(len(goods)):
    acc=0
    for v in vals[i]:
        if acc+v>500:
            break
        acc+=v
        kup.append(v)

print(len(kup), sum(kup))
