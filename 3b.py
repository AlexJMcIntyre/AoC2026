file = open("3.txt")
lines = file.readlines()

map = ""

WIDTH = len(lines[0].strip())
HEIGHT = len(lines)

for l in lines:
    map += l.strip()

def read(x,y):
    if x >= WIDTH or x < 0 or y >= HEIGHT or y < 0:
        return False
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
        #print("possible first corner at ",x,y)
        #search for a top right corner in every square right and equal below
        for x1 in range (x+1, WIDTH):
            for y1 in range(y, HEIGHT):
                if isTree(x1, y1):
                    #print("possible second corner at ",x1,y1)
                    xdiff = x1 - x
                    ydiff = y1 - y
                    x2 = x1-ydiff
                    y2 = y1+xdiff
                    x3 = x2 - xdiff
                    y3 = y2 - ydiff
                    if isTree(x2, y2) and isTree(x3, y3):
                        ans += 1

print(ans)