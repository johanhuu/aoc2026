import math
from collections import Counter


def parse_input():
    # with open("files/example1.txt") as file:
    with open("files/data1.txt") as file:
        return [int(line.strip()) for line in file]


def part1(val_count_sorted):
    return math.prod(v for v, _ in val_count_sorted[-3:])


def part2(val_count_sorted):
    return math.prod(v for v, _ in val_count_sorted[:3])


def main() -> None:
    data = parse_input()
    counter = Counter(data)
    items = sorted(counter.items(), key=lambda item: item[1])
    print(f"Part 1 answer: {part1(items)}")
    print(f"Part 2 answer: {part2(items)}")


if __name__ == "__main__":
    main()
