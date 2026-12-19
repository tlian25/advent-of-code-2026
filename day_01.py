from typing import Any
from pathlib import Path

from utils.inputs import read_input_lines
from collections import Counter
from heapq import heappop, heappush


def _read_input() -> list[int]:
    # Use own filename to part day number and read input
    lines = read_input_lines(int(Path(__file__).name.split("_")[1].replace(".py", "")))
    return [int(l) for l in lines]


def part1() -> Any:
    nums = _read_input()
    counts = Counter(nums)

    h = []  # heap
    for n, count in counts.items():
        heappush(h, (-count, n))

    s = 1
    for _ in range(3):
        _, n = heappop(h)
        s *= n

    return s


def part2() -> Any:
    nums = _read_input()
    counts = Counter(nums)

    h = []  # heap
    for n, count in counts.items():
        heappush(h, (count, n))

    s = 1
    for _ in range(3):
        _, n = heappop(h)
        s *= n

    return s


if __name__ == "__main__":
    p1 = part1()
    print(f"Part 1: {p1}")
    p2 = part2()
    print(f"Part 2: {p2}")
