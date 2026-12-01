def to(n):
    al='0123456789ABCDEFGHIJKLMNO'
    rs=''
    while n>0:
        rs=al[n%25]+rs
        n//=25
    return rs


for x in '0123456789ABCDEFGHIJKLMNO':
    ex = int(f'1{x}2{x}3{x}4{x}5',25)+int(f"2{x}024",25)+int(f"1{x}099",25)
    if ex%24==0:
        print(ex/24)
