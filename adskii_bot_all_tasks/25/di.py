def dels(n):
    d=[]
    for i in range(2,n):
        if n%i==0:
            d.append(i)
    return d

for t in range(902714,12341234):
    a = dels(t)
    if a.count(5)!=0:
        a.remove(5)
    if any([x for x in a if str(x)[-1]=="5"]):
        print(t, min(dels(t)))
