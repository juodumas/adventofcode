maze = {x + y * 1j: col for y, row in enumerate(open(0)) for x, col in enumerate(row) if col.strip()}
sz = int(max(c.real for c in maze) + 1)
p1 = 0

for y in range(sz):
    for x in range(sz):
        c = x + y * 1j
        if maze[c] == "#":
            c2 = c + 1
            while c2.real < sz:
                y2 = (c2.real - x) * 1j
                if maze.get(c2) == "#" and maze.get(c + y2) == "#" and maze.get(c2 + y2) == "#":
                  p1 += 1
                c2 += 1

print("p1", p1)
