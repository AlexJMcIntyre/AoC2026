file = open("10.txt")
lines = file.readlines()

class tile():
    def __init__(self, x, y, t):
        self.x = x
        self.y = y

        if t == '#':
            self.type = 'c'
        elif t=='.' or t=='@':
            self.type = 'p'
        elif t=='S':
            self.type = 's'
        self.distance = None

class robot():
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.distance_to_shelter = None

class map():
    def __init__(self):
        self.tiles = []
        self.robots = []
        self.minimum = 0

    def find_tile(self,x,y):
        for t in self.tiles:
            if t.x == x and t.y == y:
                return t
    def reset(self):
        for t in self.tiles:
            t.distance = None

    def find_unvisitied_neighbours(self, t):
        above = self.find_tile(t.x, t.y-1)
        below = self.find_tile(t.x, t.y+1)
        left = self.find_tile(t.x+1, t.y)
        right = self.find_tile(t.x-1, t.y)

        r = []
        for d in (above, below, left, right):
            if d and d.type in ('p','s') and d.distance is None:
                r.append(d)
        return r
        


maps = []

# load all maps to list
m = map()
y = 0
for line in lines:
    if line.strip() == '':
        maps.append(m)
        y=0
        m=map()
    for c in enumerate(line.strip()):
        m.tiles.append(tile(c[0],y,c[1]))
        if c[1] == '@':
            m.robots.append(robot(c[0],y))
            m.tiles[-1].distance = 0
    y+=1
maps.append(m) # save final map

ans = []
for m in maps:
    for r in m.robots:
        m.reset
        start = m.find_tile(r.x,r.y)
        start.distance = 0
        working = [start,]
        while working:
            for t in working:
                ft = m.find_unvisitied_neighbours(t)
                for f in ft:
                    f.distance = t.distance + 1
                    if f.type == 's':
                        r.distance = t.distance + 1
                        print(r.distance)
                        m.minimum+=(r.distance)
                        working = []
                        break
                    working.append(f)
                if t in working:
                    working.remove(t)
    ans.append(m.minimum)

i = 1
for a in ans:
    i*=a
print(i)
