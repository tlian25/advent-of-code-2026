from typing import Any
from pathlib import Path

from utils.inputs import read_input_lines


def _read_input() -> list[str]:
    # Use own filename to part day number and read input
    return read_input_lines(int(Path(__file__).name.split("_")[1].replace(".py", "")))


def part1() -> Any:
    l = _read_input()
    return None


def part2() -> Any:
    l = _read_input()
    return None


if __name__ == "__main__":
    p1 = part1()
    print(f"Part 1: {p1}")
    p2 = part2()
    print(f"Part 2: {p2}")
