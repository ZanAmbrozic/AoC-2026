def can_fit(code: str, seq: str):
    size = len(seq)
    seq_l = list(seq)
    for sub in (code[i-size:i] for i in range(size, len(code)+size, size)):
        for index, (char_code, char_seq) in enumerate(zip(sub, seq_l)):
            if char_code == char_seq:
                continue
            if char_code == "?":
                continue
            if char_seq == "?":
                seq_l[index] = char_code
                continue
            return False
    return True


lines = []
res = 0
for line in open("input.txt"):
    line = line.strip()
    lines.append(line)

    # part 1
    for i in range(1, len(line) + 1):
        if can_fit(line, "?" * i):
            res += i
            break


print(res)

# part 2
lines = "".join(lines)
for i in range(1, len(lines) + 1):
    if can_fit(lines, "?" * i):
        print(i)
        break

# I tried bruteforcing part 1 (it worked, s l o w l y) but saw that part 2 will likely solve part 1 aswell
# can_fit was originally meant as a helper function, but I realised that if I just throw wildcards into it,
# it simply gets the result (I initially wanted for it to just check wether the seq can fit into barcode)
