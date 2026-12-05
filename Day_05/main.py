input_types = {
    "add": 0,
    "mul": 1,
    "div": 2,
    "repl": 3,
    "oct": 4,
    "bksp": 5
}

def process_input(input: str):
    input = input.strip("[]")
    if input.isdigit():
        return input_types["add"], int(input), None
    if input.startswith("*"):
        return input_types["mul"], int(input[1]), None
    if input.startswith("/"):
        return input_types["div"], int(input[1]), None
    if "->" in input:
        return input_types["repl"], int(input[0]), int(input[-1])
    if input == "oct":
        return input_types["oct"], None, None
    if input == "bksp":
        return input_types["bksp"], None, None

def press_button(command: int, a: int | None, b: int | None, number: int):
    match command:
        case 0:
            return number * 10 + a
        case 1:
            return number * a
        case 2:
            return number // a
        case 3:
            return int(str(number).replace(str(a), str(b)))
        case 4:
            return int(oct(number)[2:])
        case 5:
            return number // 10

def get_all_numbers(inputs, max_depth=None):
    queue = [(0, 0)]
    was_queued = {0}
    while queue:
        number, depth = queue.pop(0)

        if depth == max_depth:
            continue

        for command, a, b in inputs:
            out = press_button(command, a, b, number)
            if out > 9999:
                continue

            if out in was_queued:
                continue

            was_queued.add(out)
            queue.append((out, depth+1))

    return was_queued


with open('input.txt') as f:
    line = f.readline().strip()

    inputs = tuple(process_input(i) for i in line.split())

    # part 1
    print(sum(get_all_numbers(inputs, max_depth=3)))

    # part 2
    print(sum(get_all_numbers(inputs, max_depth=None)))

# the old solution is in main_old.py, but I knew that, with part 2, I can also solve part 1
# I don't know what I did wrong, but recursion simply did not work (always hit the recursion limit heh), could be a skill issue
# now I simply process numbers in queue and apply all possible button presses

# (not 100% about this but) numbers have to be added to the end and taken from the front so it works correctly
# the reason is that they are checked if they have been visited before
# so for example number 1 at depth 1 will result in more numbers than number 1 at depth 2 (if depth is limited)
# hence we must keep the depth 1
# (while writing this, I got a flashback to writing the trace of search algorithms on the whiteboard in uni)
