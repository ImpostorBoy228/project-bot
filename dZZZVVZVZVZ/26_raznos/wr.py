f = open("26var11.txt").readlines()
d = []
for s in f:
    d.append([int(x) for x in s.strip().split()])

def x(n):
    return (n**2+n**2)**0.5

d = sorted(d, key=lambda p: p[0]+x(p[1]))
l=[]
for i in d:
    if l:
        if l[-1][0] + x(l[-1][1]) <= i[0]:
            l.append(i)
    else:
        l.append(i)
print(len(l), "\n", l)
