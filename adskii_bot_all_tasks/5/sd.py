def ch(n):
    res = ""
    while n>0:
        res = str(n%4)+res
        n//=4
    return res

def f(n):
    s = ch(n)
    if n%4==0:
        s = s + s[-2:]
    else:
        s = s+ ch(2*(n%4))
    return int(s,4)

for n in range(4,1212321):
    if f(n)>=1025:
        print(n)


