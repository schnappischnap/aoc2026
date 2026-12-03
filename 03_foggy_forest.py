from itertools import combinations


def part_1(data: str):
    trees = set((x, y)
                for y, line in enumerate(data.splitlines())
                for x, c in enumerate(line)
                if c == "#")

    return sum(abs(x0 - x1) == abs(y0 - y1) and
               (x0, y1) in trees and (x1, y0) in trees
               for (x0, y0), (x1, y1) in combinations(trees, r=2)) // 2


def part_2(data: str):
    trees = set((x, y)
                for y, line in enumerate(data.splitlines())
                for x, c in enumerate(line)
                if c == "#")

    squares = set()
    for (x0, y0), (x1, y1) in combinations(trees, r=2):
        dx, dy = x1 - x0, y1 - y0
        t2 = (x0 - dy, y0 + dx)
        t3 = (x1 - dy, y1 + dx)
        if t2 in trees and t3 in trees:
            squares.add(tuple(sorted([(x0, y0), (x1, y1), t2, t3])))

    return len(squares)


if __name__ == "__main__":
    with open("03_input.txt", "r") as f:
        puzzle_input = f.read()
        print("Part 1: " + str(part_1(puzzle_input)))
        print("Part 2: " + str(part_2(puzzle_input)))
