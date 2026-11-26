o = open("./II.t").readlines()
d = open("./IX.t").readlines()

ex = r"(?:\b[А-Яа-яЁё]*(По)|(по)[А-Яа-яёЁ]*\b)"
ex2 = r"(?:\b(По)|(по)\b)"
import re
a=0
for u in o:
    a+=len(re.findall(ex, u))

for u in d:
    a+=len(re.findall(ex, u))
print(a)
b=0
for u in o:
    b+=len(re.findall(ex2, u))

for u in d:
    b+=len(re.findall(ex2, u))
print(a-b)

