file = open("9.txt")
lines = file.readlines()
height = len(lines)
width = len(lines[0].strip())

class tile():
    def __init__(self,x , y, type):
        self.x = x
        self.y = y
        self.type = type
        self.connections = (None,None,None,None) #above, left, below, right
        self.known = False
        self.cost = 0
        self.give_cons()
        self.neighbours = None

    def give_cons(self):
        if self.type == '#':
            # obstruction
            self.connections = (-1, -1, -1, -1)
            self.known = True
        elif self.type == '.':
            # damage
            self.connections = (0, 0, 0, 0)
        elif self.type == '|':
            # verticle trace
            self.connections = (1, -1, 1, -1)
            self.known = True
            self.cost = 2
        elif self.type == '-':
            # horizontal trace
            self.connections = (-1, 1, -1, 1)
            self.known = True
            self.cost = 3
        elif self.type == 'F':
            # below and right
            self.connections = (-1, 1, 1, -1)
            self.known = True
            self.cost = 5
        elif self.type == '7':
            # below and left
            self.connections = (-1, -1, 1, 1)
            self.known = True
            self.cost = 7
        elif self.type == 'L':
            # above and left
            self.connections = (1, 1, -1, -1)
            self.known = True
            self.cost = 11
        elif self.type == 'J':
            # above and right
            self.connections = (1, -1, -1, 1)
            self.known = True
            self.cost = 13


tiles = []
for line in enumerate(lines):
    y = line[0]
    for char in enumerate(line[1].strip()):
        x = char[0]
        tiles.append(tile(x,y,char[1]))



nulltile = tile(None,None,'#')

def get_tile(x,y):
    for t in tiles:
        if t.x == x and t.y == y:
            return t
    return nulltile

print("calculating neighbours")     
for t in tiles:
    t.neighbours = (get_tile(t.x, t.y-1), get_tile(t.x-1, t.y), get_tile(t.x, t.y+1), get_tile(t.x+1, t.y))


def identify(t):
    a = t.neighbours[0].connections[2]
    l = t.neighbours[1].connections[1]
    b = t.neighbours[2].connections[0]
    r = t.neighbours[3].connections[3]

    if (a==1 and b==1) or (l==-1 and r==-1):
        t.type = '|'
        t.give_cons()
        return True

    elif (l==1 and r==1) or (a==-1 and b==-1):
        t.type = '-'
        t.give_cons()
        return True

    elif (r==1 and b==1) or (a==-1 and l==-1):
        t.type = 'F'
        t.give_cons()
        return True

    elif (l==1 and b==1) or (a==-1 and r==-1):
        t.type = '7'
        t.give_cons()
        return True

    elif (a==1 and r==1) or (l==-1 and b==-1):
        t.type = 'L'
        t.give_cons()
        return True

    elif (a==1 and l==1) or (b==-1 and r==-1):
        t.type = 'J'                    
        t.give_cons()
        return True
    
    else:
        return False

print("identifying traces")
helping = True
searchbox = [u for u in tiles if not u.known]
while helping:
    helping = False
    for u in searchbox:
        if identify(u):
            searchbox.remove(u)
            helping = True
            break

def printmap():
    for y in range(height):
        row = ""
        for x in range(width):
            row+=get_tile(x,y).type
        print(row)

printmap()

ans = 0
for t in tiles:
    ans += (t.cost * (1 + t.y + (1000*t.x)))
print(ans)