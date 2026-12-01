from collections import Counter
from math import prod

c = Counter(map(int, open(0))).most_common()
print('p1', prod(v for v, _ in c[0:3]))
print('p2', prod(v for v, _ in c[-3:]))
