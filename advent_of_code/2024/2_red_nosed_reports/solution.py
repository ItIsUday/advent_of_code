from itertools import pairwise, starmap
from operator import sub
from typing import Callable


def safe_reports(reports: list[list[int]], check_safe: Callable[[list[int]], bool]) -> int:
    return sum(map(check_safe, reports))


def is_report_safe(report: list[int]) -> bool:
    diffs = list(starmap(sub, pairwise(report)))
    increasing = all(map(lambda diff: diff < 0 and 1 <= -diff <= 3, diffs))
    decreasing = all(map(lambda diff: diff > 0 and 1 <= diff <= 3, diffs))

    return increasing or decreasing


def is_report_safe_with_dampen(report: list[int]) -> bool:
    if is_report_safe(report):
        return True

    for i, (x, y) in enumerate(pairwise(report)):
        diff = x - y
        if not (diff < 0 and 1 <= -diff <= 3):
            new_report = report.copy()
            new_report.pop(i)
            if is_report_safe(new_report):
                return True

            new_report = report.copy()
            new_report.pop(i + 1)
            if is_report_safe(new_report):
                return True

            break

    for i, (x, y) in enumerate(pairwise(report)):
        diff = x - y
        if not (diff > 0 and 1 <= diff <= 3):
            new_report = report.copy()
            new_report.pop(i)
            if is_report_safe(new_report):
                return True

            new_report = report.copy()
            new_report.pop(i + 1)
            if is_report_safe(new_report):
                return True

            break


    return False


def main():
    with open('input.txt') as input_file:
        reports = list(map(lambda report: list(map(int, report.split())), input_file.readlines()))
    # print(f"Part 1: {safe_reports(reports, is_report_safe)}")
    print(f"Part 2: {safe_reports(reports, is_report_safe_with_dampen)}")


if __name__ == "__main__":
    main()
