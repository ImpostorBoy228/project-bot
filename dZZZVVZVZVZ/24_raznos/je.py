f = open("24var11.txt").readline()
d=[]
for i in range(len(f)):
    if f[i]=='A': d.append(i)
p=[]
for i in range(len(d)-500):
    p.append(d[i+500]-d[i]+1)

print(min(p))
