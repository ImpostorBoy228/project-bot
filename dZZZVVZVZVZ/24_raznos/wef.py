f = open("24var03.txt").readline().strip()
import re
c=0

l=[]
for u in :
    if u.count("1")!=700:
        continue
    y = re.findall(r"CAT", u)
    if len(y)>=4:
        c+=1
print(c)
