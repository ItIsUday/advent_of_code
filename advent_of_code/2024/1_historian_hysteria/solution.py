from collections import Counter


def total_distance(list1: list[int], list2: list[int]) -> int:
    return sum(map(lambda l1, l2: abs(l1 - l2), sorted(list1), sorted(list2)))


def similarity_scores(list1: list[int], list2: list[int]) -> int:
    list2_counts = Counter(list2)
    return sum(map(lambda l1: l1 * list2_counts[l1], list1))


def main():
    with open('input.txt') as input_file:
        lines = input_file.readlines()
        list1, list2 = [], []
        for line in lines:
            l1, l2 = map(int, line.split())
            list1.append(l1)
            list2.append(l2)
    print(f"Part 1: {total_distance(list1, list2)}")
    print(f"Part 2: {similarity_scores(list1, list2)}")


if __name__ == "__main__":
    main()
