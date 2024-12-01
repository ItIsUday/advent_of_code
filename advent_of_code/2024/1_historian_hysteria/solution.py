from collections import Counter

from more_itertools import unzip


def total_distance(list1: list[int], list2: list[int]) -> int:
    return sum(map(lambda l1, l2: abs(l1 - l2), sorted(list1), sorted(list2)))


def similarity_scores(list1: list[int], list2: list[int]) -> int:
    list2_counts = Counter(list2)
    return sum(map(lambda l1: l1 * list2_counts[l1], list1))


def main():
    with open('input.txt') as input_file:
        lines = input_file.readlines()

    list1, list2 = unzip(map(str.split, lines))
    list1, list2 = list(map(int, list1)), list(map(int, list2))

    print(f"Part 1: {total_distance(list1, list2)}")
    print(f"Part 2: {similarity_scores(list1, list2)}")


if __name__ == "__main__":
    main()
