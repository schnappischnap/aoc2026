from collections import Counter
from itertools import pairwise

WAYPOINT = {c: i for i, c in enumerate("roygbv")}


def part_1(data: str):
    return sum(6 - (WAYPOINT[c0] - WAYPOINT[c1]) % 6 for c0, c1 in pairwise("r" + data))


def part_2(data: str):
    program = Counter(data)
    rearranged = "".join(c * program[c] for c in "rvbgyo")
    return sum(6 - (WAYPOINT[c0] - WAYPOINT[c1]) % 6 for c0, c1 in pairwise("r" + rearranged))


if __name__ == "__main__":
    with open("02_input.txt", "r") as f:
        puzzle_input = f.read()
        print("Part 1: " + str(part_1(puzzle_input)))
        print("Part 2: " + str(part_2(puzzle_input)))
