from collections import defaultdict
from math import sqrt


def part_1(data: str):
    graph = defaultdict(set)
    for line in data.splitlines():
        id, others = line.split("-")
        graph[id].update(others.split(","))
        for other in others.split(","):
            graph[other].add(id)

    corners = [id for id in graph if len(graph[id]) == 2]
    node = corners[0]
    seen = set([node])
    for _ in range(int(sqrt(len(graph)) // 2)):
        node1, node2 = graph[node] - seen
        node = list(graph[node1] & graph[node2] - seen)[0]
        seen.update([node, node1, node2])
    return node


def part_2(data: str):
    graph = defaultdict(set)
    for line in data.splitlines():
        id, others = line.split("-")
        graph[id].update(others.split(","))
        for other in others.split(","):
            graph[other].add(id)

    def bfs(start, target):
        queue = [(start, 0)]
        seen = set([start])
        while queue:
            node, distance = queue.pop(0)
            if node == target:
                return distance
            for neighbour in graph[node]:
                if neighbour not in seen:
                    queue.append((neighbour, distance+1))
                    seen.add(neighbour)

    circles = [(47, 30, bfs("1", "2026")),
               (29, 59, bfs("2", "2026")),
               (56, 35, bfs("3", "2026"))]

    for x in range(100):
        for y in range(100):
            if all(abs(x - x0) + (abs(y - y0)) == r for x0, y0, r in circles):
                return f"{x},{y}"


if __name__ == "__main__":
    with open("06_input.txt", "r") as f:
        puzzle_input = f.read()
        print("Part 1: " + str(part_1(puzzle_input)))
        print("Part 2: " + str(part_2(puzzle_input)))
