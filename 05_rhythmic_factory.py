from itertools import product


def press(button, value):
    match list(button):
        case ["[", i, "]"]:
            return int(str(value) + i)
        case ["[", "*", i, "]"]:
            return value * int(i)
        case ["[", "/", i, "]"]:
            return value // int(i)
        case ["[", i, "-", ">", j, "]"]:
            return int(str(value).replace(i, j))
        case ["[", "o", "c", "t", "]"]:
            return int(format(value, "o"))
        case ["[", "b", "k", "s", "p", "]"]:
            return value // 10


def part_1(data: str):
    answers = set([0])
    for i in range(1, 4):
        for buttons in product(data.split(), repeat=i):
            value = 0
            for button in buttons:
                value = press(button, value)
            answers.add(value)
    return sum(answers)


def part_2(data: str):
    answers = set([0])
    queue = [0]
    while queue:
        value = queue.pop(0)
        for button in data.split():
            new_value = press(button, value)
            if new_value <= 9999 and new_value not in answers:
                answers.add(new_value)
                queue.append(new_value)
    return sum(answers)


if __name__ == "__main__":
    with open("05_input.txt", "r") as f:
        puzzle_input = f.read()
        print("Part 1: " + str(part_1(puzzle_input)))
        print("Part 2: " + str(part_2(puzzle_input)))
