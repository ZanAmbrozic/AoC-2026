from collections import defaultdict
from functools import reduce

items = defaultdict(int)
for line in open("input.txt"):
    items[int(line)] += 1

res = list(sorted(items.keys(), key=lambda x: items[x], reverse=True))

# part 1
print(reduce(lambda a, b: a * b, res[:3]))  # remembered reduce exists :)

# part 2
print(reduce(lambda a, b: a * b, res[-3:]))
