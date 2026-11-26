f = open("k.lol", "r").readlines()

d = [int(x.strip()) for x in f]
print(d)
