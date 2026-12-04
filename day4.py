from itertools import zip_longest

from more_itertools import chunked


def parse_input(path: str) -> list[str]:
    with open(path) as file:
        return [line.strip() for line in file]


def find_minimum_instructions(barcode: str) -> int:
    n = len(barcode)

    for i in range(1, n):
        folds = list(chunked(barcode, i))

        for colors in zip_longest(*folds, fillvalue="?"):
            combinations = set(colors)
            if len(combinations) > 2 or len(combinations) == 2 and "?" not in combinations:
                break
        else:
            # If the last iteration passes the combination is valid
            return i

    # No combination found, use the whole string
    return n


def part1(data: list[str]) -> int:
    return sum(find_minimum_instructions(barcode) for barcode in data)


def part2(data: list[str]) -> int:
    barcode = "".join(data)
    return find_minimum_instructions(barcode)


def main() -> None:
    for path in ["example4", "data4"]:
        data = parse_input(f"files/{path}.txt")

        print(f"----- {path} -----")
        print(f"part 1: {part1(data)}")
        print(f"part 2: {part2(data)}")


if __name__ == "__main__":
    main()
