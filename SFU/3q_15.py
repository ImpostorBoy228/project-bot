b = range(70,91)
def check(x,a):
    return (x%a==0 or ((x in b)<=(not x%16==0)))

for a in range(1,500):
    k=1
    for x in range(1,500):
        if not check(x,a):
            k=0
    if k:
        print(a)
