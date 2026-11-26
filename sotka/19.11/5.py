def f(n):
    s = bin(n)[2:]
    if n%4==0:
        p = s + s
    else:
        p = s[:]
        l=len(s)
        for i in range(l):
            o = i+1
            p = p + s[-o]
    return int(p, 2)

mi=8908
for n in range(2345):
    if f(n)>=544:
        mi = min(mi, f(n))

print(mi)
