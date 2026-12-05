from itertools import product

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


inputs = None
with open('input.txt') as f:
    line = f.readline().strip()

    inputs = {process_input(i) for i in line.split()}

# part 1
numbers = set()
for i in range(1, 4):
    for seq in product(inputs, repeat=i):
        number = 0
        for command, a, b in seq:
            number = press_button(command, a, b, number)

        numbers.add(number)

print(sum(numbers))


# part 2
queue = [0]
was_queued = set(queue)
while queue:
    number = queue.pop(0)

    for command, a, b in inputs:
        out = press_button(command, a, b, number)
        if out > 9999:
            continue

        if out in was_queued:
            continue

        was_queued.add(out)
        queue.append(out)

print(sum(was_queued))
