from operator import pos


def parse_input(path):
    with open(path) as file:
        return file.readline().strip()


SEQUENCE = "roygbv"
WAYPOINTS = SEQUENCE * 10_000


def part1(program):
    position = 0
    for c in program:
        position = WAYPOINTS.find(c, position + 1)

    return position


def part2(program):
    weights = {c: i if i > 0 else len(SEQUENCE) for i, c in enumerate(SEQUENCE)}
    new_program = list(program)
    new_program.sort(key=lambda c: weights[c], reverse=True)

    position = 0
    for c in new_program:
        position = WAYPOINTS.find(c, position + 1)

    return position


def main():
    for path in ["example2", "data2"]:
        data = parse_input(f"files/{path}.txt")

        print(f"----- {path} -----")
        print(f"part 1: {part1(data)}")
        print(f"part 2: {part2(data)}")


if __name__ == "__main__":
    main()
