f = open("9var11.lol").readlines()
c=0
for s in f:
    a = [int(x) for x in s.strip().split()]
    deez = [x for x in a if a.count(x)==1]
    nuts = [x for x in a if a.count(x)==3]
    cd = [x for x in a if a.count(x)==2]
    if [len(x) for x in [deez,nuts,cd]]==[3,3,2] and sum(deez)<=nuts[0]:
        c+=1 
print(c)
