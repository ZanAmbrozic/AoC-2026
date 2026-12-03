trees = []
width, height = None, 0
for line in open("input.txt"):
    trees += [(height, j) for j, char in enumerate(line) if char == "#"]
    width = len(line.strip())
    height += 1

trees_lookup = set(trees)

# part 1
# limits the search for the top right point to right side of any point (in the same line)
# the existance of other two points is checked using trees_lookup set
out = 0
for ti, (ty1, tx1) in enumerate(trees):
    for (ty2, tx2) in trees[ti+1:]:
        if ty1 != ty2:
            break

        delta = tx2 - tx1
        if (ty1 + delta, tx1) in trees_lookup and (ty1 + delta, tx1 + delta) in trees_lookup:
            out += 1

print(out)

# part 2
# spent waaayyy too long here because I was trying to calculate points with angles
# in the end I realised it's not that deep
# every point is considered as the top (first) point of a square (or the top left if it is aligned)
# there is always a point to the right of that (second point)
# it searches the space right and down of the first point, but not directly below
# (if it did, it would maybe count aligned squares twice, not sure tho)
# other two points just have their x and y offsets "flipped" and are calculated from existing points
# it subtracts from x coordinate because the third point is always more left than first point
# similarly, the fourth point is always more to the left than second point (except if the square is aligned ofc)
# once calculated, it checks for points in trees_lookup and increases square count if both exist
out = 0
for ti, (ty1, tx1) in enumerate(trees):
    for (ty2, tx2) in trees[ti+1:]:
        if ty1 != ty2 and tx1 >= tx2:
            continue

        deltax = tx2 - tx1
        deltay = ty2 - ty1
        if (ty1 + deltax, tx1 - deltay) in trees_lookup and (ty2 + deltax, tx2 - deltay) in trees_lookup:
            out += 1

print(out)
