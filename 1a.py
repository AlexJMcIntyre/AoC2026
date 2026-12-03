file = open("1.txt")
lines = file.readlines()

things = {}
for l in lines:
    d = int(l.strip())
    if not d in things:
        things[d] = 1
    else:
        things[d] = things[d]+1


things = dict(sorted(things.items(), key = lambda item: item[1]))

print(list(things.items())[-1][0] * list(things.items())[-2][0] * list(things.items())[-3][0])
