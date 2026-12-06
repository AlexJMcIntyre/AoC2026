file = open("6.txt")
lines = file.readlines()


class light:
    def __init__(self, name):
        self.name = name
        self.con = []
        self.backcon = []
        self.type = ''
        self.depth = None

lights = []

def findlight(name):
    for l in lights:
        if l.name == name:
            return l
    return False


for l in lines:  # first pass, populate the list and forward connections
    t = light(l.strip().split('-')[0])
    t.con = l.strip().split('-')[1].split(',')
    lights.append(t)

# populate reverse connections:
for l in lights:
    for n in l.con:
        nlight = findlight(n)
        if nlight: # our neighbour already exists, add our name to it's connections
            nlight.backcon.append(l.name)
        else:
            # our neighbour does not exist, create it and add our name to it's connection
            t = light(n)
            t.backcon.append(l.name)
            lights.append(t)


for l in lights: # merge connections, and count cons
    l.con += l.backcon
    if len(l.con) == 2:
        l.type = 'c' #corner
        l.depth = 1
    elif len(l.con) == 3:
        l.type = 's' #side
        l.depth = 1
    else:
        l.type = 'm' #mid

d = 2

while [l for l in lights if l.depth is None]:
    toadd = []
    u = [l for l in lights if l.depth is None]
    for l in u: # for unknown lights:
        for n in l.con: # for each of our unknown light's neighbours:
            nlight = findlight(n)
            if nlight.depth:
                toadd.append(l)
                break

    for x in toadd:
        x.depth = d
        print(x.name, 'at depth', d)

    d+=1    

