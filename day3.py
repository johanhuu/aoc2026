from collections.abc import Callable


def parse_input(path: str) -> list[str]:
    with open(path) as file:
        return [line.strip() for line in file]


def count_squares(
    positions: set[tuple[int, int]],
    selector: Callable[[int, int, int, int], set[tuple[int, int]]],
) -> int:
    return sum(
        1
        for r1, c1 in positions
        for r2, c2 in positions
        if (r1, c1) != (r2, c2)
        and (new_coords := selector(r1, c1, r2, c2))
        and new_coords.issubset(positions)
    )


def part1(positions: set[tuple[int, int]]) -> int:
    def find_square(r1, c1, r2, c2) -> set[tuple[int, int]]:
        # Count forward to avoid duplicates
        if r2 != r1 or c2 < c1:
            return set()

        side_length = c2 - c1
        p3 = (r1 + side_length, c1)
        p4 = (r2 + side_length, c2)

        return {p3, p4}

    return count_squares(positions, find_square)


def part2(positions: set[tuple[int, int]]) -> int:
    def find_skewed_square(r1, c1, r2, c2) -> set[tuple[int, int]]:
        # Count down + forward to avoid duplicates
        if r2 <= r1 or c2 <= c1:
            return set()

        dr = r2 - r1
        dc = c2 - c1
        p3 = (r1 + dc, c1 - dr)
        p4 = (r2 + dc, c2 - dr)

        return {p3, p4}

    return count_squares(positions, find_skewed_square) + part1(positions)


def main() -> None:
    for path in ["example3", "data3"]:
        data = parse_input(f"files/{path}.txt")
        positions = {
            (r, c)
            for r, row in enumerate(data)
            for c, char in enumerate(row)
            if char == "#"
        }

        print(f"----- {path} -----")
        print(f"part 1: {part1(positions)}")
        print(f"part 2: {part2(positions)}")


if __name__ == "__main__":
    main()
