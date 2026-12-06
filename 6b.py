file = open("6.txt")
lines = file.readlines()


class light:
    def __init__(self, name):
        self.name = name
        self.con = []
        self.backcon = []
        self.type = ''
        self.depth = None
        self.x = None
        self.y = None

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
        #print(x.name, 'at depth', d)

    d+=1    

# start allocating homebrew coordinates:
for l in lights:
    if l.type=='c':
        c1 = l
        break

#print(c1.name, 'is corner 0,0')
c1.x = 0
c1.y = 0
#c1 is our first corner. Pick a neighbour, this is our next light along the x axis:

u = findlight(c1.con[0])
u.x = 1
u.y = 0
#print(u.name, 'is x=', u.x)

def find_ux_side(l):
    for n in l.con:
        nlight = findlight(n)
        if nlight.type == 's' and nlight.x is None:
            return nlight
    return False

last = None
def crawl_ux_side(l):
    global last
    n = find_ux_side(l)
    if n:
        n.x = l.x+1
        n.y = 0
        #print(n.name,'is x', n.x)
        last = n
        crawl_ux_side(n)

    
crawl_ux_side(u)
for n in last.con:
    nlight = findlight(n)
    if nlight.type == 'c':
        c2 = nlight
        c2.x = last.x+1
        c2.y = 0
        #print(c2.name, 'is corner 2, x=', c2.x, 'y', c2.y)

#now do y
u = findlight(c1.con[1])
u.x = 0
u.y = 1
#print(u.name, 'is y=', u.y)


def find_uy_side(l):
    for n in l.con:
        nlight = findlight(n)
        if nlight.type == 's' and nlight.y is None:
            return nlight
    return False

last = None
def crawl_uy_side(l):
    global last
    n = find_uy_side(l)
    if n:
        n.y = l.y+1
        n.x = 0
        #print(n.name,'is y', n.y)
        last = n
        crawl_uy_side(n)

crawl_uy_side(u)
for n in last.con:
    nlight = findlight(n)
    if nlight.type == 'c':
        c3 = nlight
        c3.y = last.y+1
        c3.x = 0
        #print(c3.name, 'is corner 2, x=', c3.x, 'y', c3.y)

while True:
    ulist = [l for l in lights if l.x is None] # unknown lights:
    if not ulist:
        break
    else:
        for l in ulist:
            knownx = []
            knowny = []
            for n in l.con:
                nlight = findlight(n)
                if nlight.x is not None:
                    knownx.append(nlight.x)
                if nlight.y is not None:
                    knowny.append(nlight.y)
            if len(knownx)>1 and len(knowny)>1:
                l.x = max(knownx)
                l.y = max(knowny)
                #print(l.name, 'x=', l.x, 'y=', l.y)

a1 = findlight('1')
a2 = findlight('2')
a3 = findlight('3')
ax = findlight('2026')
            
# print(a1.x, a1.y)
# print(a2.x, a2.y)
# print(a3.x, a3.y)
# print(ax.x, ax.y)

#axis are transposed and new y axis is inverted
print(47 + (a1.y-ax.y), 30 + (ax.x-a1.x))