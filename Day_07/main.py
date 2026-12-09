from functools import cache
from collections import defaultdict
from sympy.matrices import Matrix, zeros

def resolve_line(line):
    if line[1] == "at":
        a, b = line[2].split(",")
        return 0, int(a), int(b)
    if line[-2] == "from":
        a, b = line[1].split(",")
        return 1, int(a), int(b), line[-1]
    if line[1] == "between":
        return 2, line[-3], line[-1]


graph = {}
whole_graph = defaultdict(list)
arguments_graph = defaultdict(list)
for line in open("input.txt"):
    line = line.strip().split()
    data = resolve_line(line[1:])
    graph[line[0]] = data
    whole_graph[line[0]].append(data)
    match data[0]:
        case 1:
            arguments_graph[data[-1]].append(line[0])
        case 2:
            arguments_graph[data[-1]].append(line[0])
            arguments_graph[data[-2]].append(line[0])


@cache
def dfs(point):
    data = graph[point]
    match data[0]:
        case 0:
            return data[1:]
        case 1:
            pos = dfs(data[3])
            return data[1] + pos[0], data[2] + pos[1]
        case 2:
            pos1 = dfs(data[1])
            pos2 = dfs(data[2])
            return (pos1[0] + pos2[0]) // 2, (pos1[1] + pos2[1]) // 2


def propagate_leaves():
    obtainable_graph = {}
    queue = [(point, item) for point, sublist in whole_graph.items() for item in sublist]

    while True:
        new_queue = []
        removed = False
        while queue:
            point, data = queue.pop()
            match data[0]:
                case 0:
                    obtainable_graph[point] = data[1:]
                    removed = True
                case 1:
                    if (pos := obtainable_graph.get(data[3], None)) is not None:
                        obtainable_graph[point] = pos[0] + data[1], pos[1] + data[2]
                        removed = True
                        continue
                    if (pos := obtainable_graph.get(point, None)) is not None:
                        obtainable_graph[data[3]] = pos[0] - data[1], pos[1] - data[2]
                        removed = True
                        continue
                    new_queue.append((point, data))
                case 2:
                    if (pos1 := obtainable_graph.get(data[1], None)) is not None and (pos2 := obtainable_graph.get(data[2], None)) is not None:
                        obtainable_graph[point] = (pos1[0] + pos2[0]) // 2, (pos1[1] + pos2[1]) // 2
                        removed = True
                        continue
                    if (pos1 := obtainable_graph.get(point, None)) is not None and (pos2 := obtainable_graph.get(data[1], None)) is not None:
                        obtainable_graph[data[2]] = 2 * pos1[0] - pos2[0], 2 * pos1[1] - pos2[1]
                        removed = True
                        continue
                    if (pos1 := obtainable_graph.get(point, None)) is not None and (pos2 := obtainable_graph.get(data[2], None)) is not None:
                        obtainable_graph[data[1]] = 2 * pos1[0] - pos2[0], 2 * pos1[1] - pos2[1]
                        removed = True
                        continue
                    new_queue.append((point, data))

        if not removed:
            break

        queue = new_queue

    return obtainable_graph


# part 1
# pretty simple dfs
res = dfs("SHOVEL")
print(f"{res[0]},{res[1]}")


def construct_matrix():
    points = list(set(graph.keys()) | set(arguments_graph.keys()))
    indices = {p: i for i, p in enumerate(points)}

    rows = [(point, item) for point, sublist in whole_graph.items() for item in sublist]

    Ax = zeros(len(rows), len(points)+1)
    Ay = zeros(len(rows), len(points) + 1)
    for i, (point, data) in enumerate(rows):
        match data[0]:
            case 0:
                Ay[i, indices[point]] = 1
                Ax[i, indices[point]] = 1

                Ay[i, -1] = data[1]
                Ax[i, -1] = data[2]
            case 1:
                Ay[i, indices[point]] = 1
                Ay[i, indices[data[3]]] = -1
                Ax[i, indices[point]] = 1
                Ax[i, indices[data[3]]] = -1

                Ay[i, -1] = data[1]
                Ax[i, -1] = data[2]
            case 2:
                Ay[i, indices[point]] = 2
                Ay[i, indices[data[1]]] = -1
                Ay[i, indices[data[2]]] = -1
                Ax[i, indices[point]] = 2
                Ax[i, indices[data[1]]] = -1
                Ax[i, indices[data[2]]] = -1

                Ay[i, -1] = 0
                Ax[i, -1] = 0

    Ay, pivoty = Ay.rref()
    Ax, pivotx = Ax.rref()

    print(pivoty == pivotx)

    pivot_index = pivoty.index(indices['X'])
    y = Ay[(pivot_index, -1)]
    x = Ax[(pivot_index, -1)]

    print(f'{y},{x}')


# part 2
# my god
# I was trying with propagating levels, but it is impossible with the input
# then I tried numpy linear equation solver but the matrix is not square
# then I googled :(
# it led me to this rref thing (reduced row echelon form) and this actually helped me solve it
# turns out my numpy solution was like 95% there, but missing this step
construct_matrix()




