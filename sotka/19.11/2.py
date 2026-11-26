print("w x y z")
for w in range(2):
    for x in range(2):
        for y in range(2):
            for z in range(2):
                f = ( not (x<=y) ) or ( (not z) == (w<=x) ) or w
                if not f:
                    print(w,x,y,z)
