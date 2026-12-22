f = open("26_.txt").readlines()

hm = {"id": 214}
k = 24753
rc = 0

for s in f:
# 15036 24753
# 00:00:01 6860 1337
    r = s.strip().split()
    if len(r)<3: continue
    if r[1] not in hm:
        hm[r[1]] = int(r[2])
    else:
        val = hm[r[1]]
        hm[r[1]] = val + int(r[2])

print(sorted(hm.items(), key=lambda x: x[1]))

rcs=[]
for s in f:
    r = s.strip().split()
    if len(r)<3: continue
    t = r[0].split(":")
    if rc + int(r[2])>k:
        if int(t[0])<12:
            rcs.append(rc)
        rc=0
        continue
    rc+=int(r[2])

print(rcs)
