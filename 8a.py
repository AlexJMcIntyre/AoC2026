file = open("8.txt")
lines = file.readlines()

seed = lines[0].strip().split(" ")[1]
start = int(lines[1].strip().split(" ")[2])
length = int(lines[2].strip().split(" ")[2])

n = 1
while len(seed)<start+length:
    seed += seed[n-1:n-1+n][::-1]
    n+=1

print(seed[start-1:start-1+length])