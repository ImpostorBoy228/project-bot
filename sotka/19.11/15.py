b = range(200, 301)
for a in range(1,12412):
    k=1
    for x in range(1,12412):
        f = x%a==0 or ((x in b)<= (not x%77==0))
        if not f:
            k=0
    if k:
        print(a)
