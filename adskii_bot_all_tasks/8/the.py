import itertools
al=[x for x in sorted("ФЛАМИНГО")]
c=0
g=0
for t in itertools.product(al, repeat=5):
    c+=1
    if c%2 and t[0]!='Н' and ''.join(t).count("О")<=1:
        g+=1

print(g)
