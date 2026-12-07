file = open("7.txt")
lines = file.readlines()

class location():
    def __init__(self, name):
        self.name = name
        self.con = None
        self.between = None
        self.x = None
        self.y = None
        self.known = False
        self.connected = False

locations = []

def get_location(name):
    for l in locations:
        if l.name == name:
            return l
    print("error, searched but did not find", name)

# first pass, populate location names only
for line in lines:
    locations.append(location(line.strip().split(" ")[0])) 

# second pass, populate neighours or known locations
for line in lines:
    thisloc = get_location(line.strip().split(" ")[0])
    if line.strip().split(" ")[2] == 'at':  # AT
        thisloc.x = int(line.strip().split(" ")[3].split(",")[0])
        thisloc.y = int(line.strip().split(" ")[3].split(",")[1])
        thisloc.known = True
        #print(thisloc.name,"known from text at", thisloc.x, thisloc.y)
    
    elif line.strip().split(" ")[3] == 'from':  # From
        fromloc = get_location(line.strip().split(" ")[4])
        if fromloc:
            thisloc.con = (int(line.strip().split(" ")[2].split(",")[0]), int(line.strip().split(" ")[2].split(",")[1]), fromloc)
        else:
            print("skipping",line.strip().split(" ")[4])

    elif line.strip().split(" ")[2] == 'between':  # Between
        thisloc.between = (get_location(line.strip().split(" ")[3]), get_location(line.strip().split(" ")[5]))

def find_connected(loc):
    loc.connected = True
    #print("connecting", loc.name)
    if loc.known:
        return
    elif loc.con is not None:
        find_connected(loc.con[2])
    elif loc.between is not None:
        find_connected(loc.between[0])
        find_connected(loc.between[1])

find_connected(get_location('SHOVEL'))

worklist = [l for l in locations if l.connected and not l.known]
while worklist:
    for w in worklist:
        # check this location and see if we can get co-ords:
        if w.con:
            if w.con[2].known:
                w.x = w.con[2].x + w.con[0]
                w.y = w.con[2].y + w.con[1]
                w.known = True
                worklist.remove(w)
                break

        if w.between:
            if w.between[0].known and w.between[1].known:
                w.x = (w.between[0].x + w.between[1].x)/2
                w.y = (w.between[0].y + w.between[1].y)/2
                w.known = True
                worklist.remove(w)
                break
    
s= get_location('SHOVEL')
print(s.x, s.y)