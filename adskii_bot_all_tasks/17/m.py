f = open("17_2013.txt").readlines()
h = []
for s in f:
    a = int(s.strip())
    if (a%10==2 or a%10==7) and (a%3==0 or a%11==0):
        h.append(a)
        print(a)
print(len(h), min(h))
