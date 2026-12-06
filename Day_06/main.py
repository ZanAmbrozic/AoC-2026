from collections import defaultdict
from functools import reduce
import heapq


graph = defaultdict(set)
for line in open("input.txt"):
    line = line.strip()

    num, conns = line.split("-")
    for num2 in conns.split(","):
        graph[int(num)].add(int(num2))
        graph[int(num2)].add(int(num))


edges = list(filter(lambda x: len(graph[x]) == 2, graph))
e1, e2, e3, e4 = edges

def dijkstra(graph, start):
    distances = {node: float('inf') for node in graph}
    distances[start] = 0

    queue = [(0, start)]

    while queue:
        current_dist, current_node = heapq.heappop(queue)

        if current_dist > distances[current_node]:
            continue

        for neighbor in graph[current_node]:
            distance = current_dist + 1

            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(queue, (distance, neighbor))

    return distances


distances = []
for edge in edges:
    distances.append(dijkstra(graph, edge))

# part 1
# the center point is the only one with the same distance to each of the edges
for edge in graph:
    if distances[0][edge] == distances[1][edge] == distances[2][edge] == distances[3][edge]:
        print(edge)
        break



# part 2
# this one is a mess
# firstly, I get all the candidates for coordinates for every edge via trilateration
# (candidates since manhattan distance produces squares instead of circles around a point and squares' edges overlap)
# then I check for a valid configuration (distances between each other point must be width or width*2 of the square)
# the check is lacking validation if only two pairs of distances are width*2, but it works without it
# after this, only one set of coordinates for edges remains
# then it uses trilateration (with both original (given) points and newly calculated edges) to get the final result
target = 2026
pos1 = (47, 30)
pos2 = (29, 59)
pos3 = (56, 35)


def triangulation_candidates(points, positions, distances):
    candidates = []
    for point, (y, x) in zip(points, positions):
        can = set()
        dist = int(distances[point])
        for i in range(dist + 1):
            can.add((y + i, x + dist - i))
            can.add((y + dist - i, x - i))
            can.add((y - i, x - (dist - i)))
            can.add((y - (dist - i), x + i))
        candidates.append(can)
    return list(reduce(set.intersection, candidates))

def dist(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


positions = (pos1, pos2, pos3)
trig_distances = dijkstra(graph, target)

width = distances[0][e2]

accepted = []
for candidate1 in triangulation_candidates([1, 2, 3], positions, distances[0]):
    for candidate2 in triangulation_candidates([1, 2, 3], positions, distances[1]):
        d1 = dist(candidate1, candidate2)
        if d1 != width and d1 != width * 2:
            continue
        for candidate3 in triangulation_candidates([1, 2, 3], positions, distances[2]):
            d2 = dist(candidate1, candidate3)
            d3 = dist(candidate2, candidate3)
            if (d2 != width and d2 != width * 2) or (d3 != width and d3 != width * 2):
                continue
            for candidate4 in triangulation_candidates([1, 2, 3], positions, distances[3]):
                d4 = dist(candidate1, candidate4)
                d5 = dist(candidate2, candidate4)
                d6 = dist(candidate3, candidate4)
                if (d4 != width and d4 != width * 2) or (d5 != width and d5 != width * 2) or (d6 != width and d6 != width * 2):
                    continue

                accepted.append((candidate1, candidate2, candidate3, candidate4))

res = triangulation_candidates([1, 2, 3, *edges], positions + accepted[0], trig_distances)
# print("all solutions:", res)
print(f"{res[0][0]},{res[0][1]}")
