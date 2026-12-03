file = open("2.txt")
line = file.readlines()

d = line[0].strip()

cs = ["r", "o", "y", "g", "b", "v" ]

def move(start, end):
    pos = 0
    for c in cs:
        if c==start:
            break
        else: 
            pos += 1

    pos += 1
    rot = 1
    while cs[pos%6] != end:
        rot+= 1 
        pos+= 1
    return rot

dist = 0

for s in range(len(d)):
    if s == 0:
        start = "r"
    else: 
        start = d[s-1]
    end = d[s]
    dist += move(start,end)

print(dist)
