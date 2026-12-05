from itertools import product

file = open("5.txt")
lines = file.readlines()

buttons = lines[0].strip().split(" ")

def button_handler(current, button):
    if button == '[bksp]':
        if len(str(current)) == 1:
            return 0
        else:
            return int(str(current)[:-1])
    elif button == '[oct]':
        return int(oct(current)[2:])
    elif '->' in button:
        t1 = button[1]
        t2 = button[4]
        return(int(str(current).replace(t1,t2)))
    elif '/' in button:
        return current//int(button[2])
    elif '*' in button:
        return current * int(button[2])
    else:
        if current == 0:
            return int(button[1])
        else:
            return int(str(current) + (button[1]))

ans = []

for i in range(3): # number of picks
    combos = product(buttons, repeat=i+1)
    for c in combos:
        s=0
        for j in range(i+1): # for term in combo
            s = button_handler(s, c[j])
        print(c, s)
        if s not in ans:
            ans.append(s)

print(ans)
print(sum(ans))