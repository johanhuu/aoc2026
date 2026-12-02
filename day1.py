import math
from collections import Counter


def parse_input(path):
    with open(path) as file:
        return [int(line.strip()) for line in file]


def part1(values_counts_sorted):
    return math.prod(v for v, _ in values_counts_sorted[-3:])


def part2(values_counts_sorted):
    return math.prod(v for v, _ in values_counts_sorted[:3])


def main():
    for path in ["example1", "data1"]:
        data = parse_input(f"files/{path}.txt")
        counter = Counter(data)
        values_counts = sorted(counter.items(), key=lambda value_count: value_count[1])

        print(f"----- {path} -----")
        print(f"part 1: {part1(values_counts)}")
        print(f"part 2: {part2(values_counts)}")


if __name__ == "__main__":
    main()
