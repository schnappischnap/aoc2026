from itertools import count


def part_1(data: str):
    answer = 0
    for line in data.splitlines():
        for i in count(1):
            barcode_indices = [set(j % i for j, c in enumerate(line) if c == colour)
                               for colour in "roygbv"]
            concatenated_sets = [j for s in barcode_indices for j in s]
            if (len(concatenated_sets) == len(set(concatenated_sets))):
                answer += i
                break
    return answer


def part_2(data: str):
    barcode = data.replace("\n", "")
    answer = 0
    for i in count(1):
        barcode_indices = [set(j % i for j, c in enumerate(barcode) if c == colour)
                           for colour in "roygbv"]
        concatenated_sets = [j for s in barcode_indices for j in s]
        if (len(concatenated_sets) == len(set(concatenated_sets))):
            answer += i
            break
    return answer


if __name__ == "__main__":
    with open("04_input.txt", "r") as f:
        puzzle_input = f.read()
        print("Part 1: " + str(part_1(puzzle_input)))
        print("Part 2: " + str(part_2(puzzle_input)))
