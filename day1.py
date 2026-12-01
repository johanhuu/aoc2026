import math
from collections import Counter


def parse_input():
    # with open("files/example1.txt") as file:
    with open("files/data1.txt") as file:
        return [int(line.strip()) for line in file]


def part1(values_counts_sorted):
    return math.prod(v for v, _ in values_counts_sorted[-3:])


def part2(values_counts_sorted):
    return math.prod(v for v, _ in values_counts_sorted[:3])


def main() -> None:
    data = parse_input()
    counter = Counter(data)
    values_counts = sorted(counter.items(), key=lambda value_count: value_count[1])
    print(f"Part 1 answer: {part1(values_counts)}")
    print(f"Part 2 answer: {part2(values_counts)}")


if __name__ == "__main__":
    main()
