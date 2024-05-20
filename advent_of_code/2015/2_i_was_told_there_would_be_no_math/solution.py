def wrapping_paper_area(box: tuple[int, int, int]) -> int:
    l, w, h = box
    areas = (l * w, w * h, l * h)
    extra_area = min(areas)
    return 2 * sum(areas) + extra_area


def ribbon_bow(box: tuple[int, int, int]) -> int:
    ribbon = 2 * (sum(box) - max(box))
    bow = box[0] * box[1] * box[2]
    return ribbon + bow


def main():
    with open('input.txt') as input_file:
        areas = list(tuple(map(int, line.split('x'))) for line in input_file)
        print(f'Part 1: {sum(map(wrapping_paper_area, areas))}')
        print(f'Part 2: {sum(map(ribbon_bow, areas))}')


if __name__ == "__main__":
    main()
