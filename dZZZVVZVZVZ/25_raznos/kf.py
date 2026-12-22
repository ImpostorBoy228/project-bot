from functools import lru_cache

@lru_cache(None)
def delo(n):
    d = []
    for u in range(2, round(n**0.5)+1):
        if n%u==0 and prime(u):
            d.append(u)
    p = d[::]
    for t in p:
        if prime(n/t):
            d.append(n/t)
    return d

@lru_cache(None)
def prime(n: int) -> bool:
    for u in range(2, round(n**0.5)+1):
        if n%u==0:
            return False
    return True

@lru_cache(None)
def check(n: int) -> bool:
    s = str(n)
    return "67" in s

for i in range(9_780_295_004, 10**11):
    o = delo(i)
    if not o:
        o = [0]
    m = max(o)+min(o)
    if m>300_000 and prime(m) and check(m):
        print(i, m)
