def solve(route):
    res = 0
    w0 = "r"
    for w1 in route:
        pos0 = waypoints.index(w0)
        pos1 = waypoints.index(w1)
        dst = pos1 - pos0 if pos1 > pos0 else 6 + (pos1 - pos0)
        res += dst
        # print(f"{w0} ({pos0}) -> {w1} ({pos1}) = {dst}")
        w0 = w1
    return res


route1 = open(0).read().strip()
waypoints = "roygbv"
sortkeys = dict(r=0, v=1, b=2, g=3, y=4, o=5)

print("p1", solve(route1))
print("p2", solve(sorted(route1, key=lambda k: sortkeys[k])))
