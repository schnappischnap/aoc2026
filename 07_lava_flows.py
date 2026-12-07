import z3


def part_1(data: str):
    positions = dict()
    for line in data.splitlines():
        positions[line.split()[0]] = line.split()[1:]

    def find_position(id):
        match positions[id]:
            case "is", "at", b:
                x, y = b.split(",")
                return (int(x), int(y))
            case "is", delta, "from", b:
                x, y = find_position(b)
                dx, dy = delta.split(",")
                return (x + int(dx), y + int(dy))
            case "is", "between", b, "and", c:
                x0, y0 = find_position(b)
                x1, y1 = find_position(c)
                return ((x0 + x1) // 2, (y0 + y1) // 2)

    x, y = find_position("SHOVEL")
    return f"{x},{y}"


def part_2(data: str):
    s = z3.Solver()

    for line in data.splitlines():
        match line.split():
            case a, "is", "at", b:
                x, y = b.split(",")
                s.add(z3.Real(f"{a}_x") == int(x))
                s.add(z3.Real(f"{a}_y") == int(y))
            case a, "is", delta, "from", b:
                dx, dy = delta.split(",")
                s.add(z3.Real(f"{a}_x") == z3.Real(f"{b}_x") + dx)
                s.add(z3.Real(f"{a}_y") == z3.Real(f"{b}_y") + dy)
            case a, "is", "between", b, "and", c:
                s.add(z3.Real(f"{a}_x") == (z3.Real(f"{b}_x") + z3.Real(f"{c}_x")) / 2)
                s.add(z3.Real(f"{a}_y") == (z3.Real(f"{b}_y") + z3.Real(f"{c}_y")) / 2)

    if s.check() == z3.sat:
        m = s.model()
        return f"{m[z3.Real("X_x")]},{m[z3.Real("X_y")]}"



if __name__ == "__main__":
    with open("07_input.txt", "r") as f:
        puzzle_input = f.read()
        print("Part 1: " + str(part_1(puzzle_input)))
        print("Part 2: " + str(part_2(puzzle_input)))
