f = open("./17var07.txt").readlines()
mi=234324
mi2=23234
c=0
for i in f:
    a = int(i)
    mi = min(mi,a)
for i in range(len(f)-1):
    h = [int(f[i]), int(f[i+1])]
    if sum([x%44 for x in h])==mi:
        mi2 = min(mi2, abs(h[0]-h[1]))
        c+=1
print(c, mi2)
