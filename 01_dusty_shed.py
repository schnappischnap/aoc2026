from collections import Counter
from functools import reduce
import operator


def part_1(data: str):
    ids = Counter(data.splitlines())
    return reduce(operator.mul, (int(id) for id, _ in ids.most_common(3)))


def part_2(data: str):
    ids = Counter(data.splitlines())
    return reduce(operator.mul, (int(id) for id, _ in ids.most_common()[-3:]))


if __name__ == "__main__":
    with open("01_input.txt", "r") as f:
        puzzle_input = f.read()
        print("Part 1: " + str(part_1(puzzle_input)))
        print("Part 2: " + str(part_2(puzzle_input)))
