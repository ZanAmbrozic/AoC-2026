def get_distance(instructions):
    out = 0
    current_pos = 0
    for instruction in instructions:
        delta = (waypoints[instruction] - current_pos) % len(colors)
        out += len(colors) if delta == 0 else delta
        current_pos = waypoints[instruction]
    return out


# r in the back because it should return 6 (convenient for sorting aswell)
# only works if the delta is [0, len) in delta == 0 check
colors = "oygbvr"
waypoints = {c: i + 1 for i, c in enumerate(colors)}
with open('input.txt') as f:
    instructions = f.readline().strip()
    # part 1
    res1 = get_distance(instructions)

    # part 2
    res2 = get_distance(sorted(instructions, key=lambda x: waypoints[x], reverse=True))

    print(res1)
    print(res2)
