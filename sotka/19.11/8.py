import itertools
al="123456"
c=0
for u in itertools.product(al,repeat=4):
    a=''.join(u)
    if a.count("3")==1 and len([x for x in a if int(x)%2==0])>len([x for x in a if int(x)%2!=0]):
        c+=1

print(c)
