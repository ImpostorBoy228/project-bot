def sh(n):
    rs = ""
    while n>1:
        rs = str(n%6)+rs
        n//=6
    return rs

for x in range(1001):
    n = sh(6**2025+6**25-x).count("0")
    if n == 2002:
        print(x)
