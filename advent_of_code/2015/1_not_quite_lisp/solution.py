from functools import reduce


def not_quite_lisp(steps: str) -> int:
    return reduce(lambda a, char: a + 1 if char == "(" else a - 1, steps, 0)


def not_quite_lisp_part2(steps: str) -> int:
    floor = 0
    for index, step in enumerate(steps, start=1):
        floor = floor + 1 if step == "(" else floor - 1
        if floor == -1:
            return index


def main():
    with open('input.txt') as input_file:
        line = input_file.readline().strip()
        print(f"Part 1: {not_quite_lisp(line)}")
        print(f"Part 2: {not_quite_lisp_part2(line)}")


if __name__ == "__main__":
    main()
