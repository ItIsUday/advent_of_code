import re
from itertools import starmap
from operator import mul
from typing import Callable


def get_multiplying_numbers(text: str) -> list[tuple[int, int]]:
    multiply_prompts = re.findall(r"mul\(\d{1,3},\d{1,3}\)", text)
    numbers_str = map(lambda mull: re.findall(r"\d{1,3}", mull), multiply_prompts)
    numbers = list(map(lambda x: (int(x[0]), int(x[1])), numbers_str))
    return numbers


def multiply_corrupted(text: str, get_numbers: Callable[[str], list[tuple[int, int]]]) -> int:
    numbers = get_numbers(text)
    return sum(starmap(mul, numbers))


def get_multiplying_numbers_2(text: str) -> list[tuple[int, int]]:
    multiply_prompts = re.findall(r"(mul\(\d{1,3},\d{1,3}\)|do\(\)|don't\(\))", text)
    filtered_prompts = []

    i = 0
    while i < len(multiply_prompts):
        prompt = multiply_prompts[i]
        if prompt == "don't()":
            while i < len(multiply_prompts) and multiply_prompts[i] != "do()":
                i += 1
        elif prompt == "do()":
            i += 1
        else:
            filtered_prompts.append(multiply_prompts[i])
            i += 1

    numbers_str = map(lambda mull: re.findall(r"\d{1,3}", mull), filtered_prompts)
    numbers = list(map(lambda x: (int(x[0]), int(x[1])), numbers_str))
    return numbers


def main():
    with open('input.txt') as input_file:
        text = input_file.read()
    print(f"Part 1: {multiply_corrupted(text, get_multiplying_numbers)}")
    print(f"Part 2: {multiply_corrupted(text, get_multiplying_numbers_2)}")


if __name__ == "__main__":
    main()
