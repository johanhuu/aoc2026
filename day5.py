from collections import deque
from itertools import product


def parse_input(path):
    with open(path) as file:
        return [
            button.removeprefix("[").removesuffix("]")
            for line in file
            for button in line.strip().split()
        ]


def apply_operation(value, operation):
    if operation == "bksp":
        value = value[:-1]
        if not value:
            value = "0"
    elif operation == "oct":
        value = oct(int(value))[2:]
    elif "->" in operation:
        a, b = operation.split("->")
        value = value.replace(a, b)
    elif "/" in operation:
        num = int(operation[1:])
        value = str(int(value) // num)
    elif "*" in operation:
        num = int(operation[1:])
        value = str(int(value) * num)
    else:
        value = value + operation if value else operation

    return value


def part1(data):
    results = set()

    for operations in product(data, repeat=3):
        num = "0"
        for operation in operations:
            num = apply_operation(num, operation)
        results.add(int(num))

    return sum(int(num) for num in results)


def part2(data):
    results = set()
    seen = set()
    queue = deque(["0"])

    while queue:
        num = queue.popleft()
        if num in seen:
            continue
        seen.add(num)
        results.add(int(num))

        for operation in data:
            new_num = apply_operation(num, operation)
            if int(new_num) < 10_000:
                queue.append(new_num)

    return sum(int(result) for result in results)


def main():
    for path in ["example5", "data5"]:
        data = parse_input(f"files/{path}.txt")

        print(f"----- {path} -----")
        print(f"part 1: {part1(data)}")
        print(f"part 2: {part2(data)}")


if __name__ == "__main__":
    main()
