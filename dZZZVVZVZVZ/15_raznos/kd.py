for a in range(4213):
    k=1
    for x in range(3245):
        for y in range(2355):
            if not ((x<4) or (x>=20) or (y>=3*x+a) or (y<100)):
                k=0

    if k:
        print(a)
