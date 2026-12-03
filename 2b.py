file = open("2.txt")
line = file.readlines()

d = line[0].strip()

cs = ["r", "o", "y", "g", "b", "v" ]

ans = 1
for c in cs:
    ans += 5 + 6*(d.count(c)-1)

print(ans)