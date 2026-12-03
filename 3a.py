file = open("3.txt")
lines = file.readlines()

map = ""

WIDTH = len(lines[0].strip())
HEIGHT = len(lines)

for l in lines:
    map += l.strip()

def read(x,y):
    return map[x + WIDTH*y]

def isTree(x,y):
    return read(x,y) == '#'

ans = 0

for se in enumerate(map):
    x = se[0]%WIDTH 
    y = se[0]//WIDTH
    s = se[1]

    if x == WIDTH-1 or y == HEIGHT-1:
        # cannot start a square here, continue
        continue

    if isTree(x,y):
        #print("possible top left at",x,y)
        for sx in range(x+1, WIDTH):
            if isTree(sx,y):
                #print("    possible top Right at", sx,y)
                for sy in range(y+1,HEIGHT):
                    if isTree(x, sy):
                        #print("        possible bottom left at", x,sy)
                        if isTree(sx,sy):
                            #print("            bottom left at ",sx,sy)
                            if abs(x-sx) == abs(y-sy):
                                ans+=1
print(ans)