from typing import Any
from pathlib import Path
from enum import StrEnum

from utils.inputs import read_input_lines
from collections import Counter


def _read_input() -> str:
    # Use own filename to part day number and read input
    return read_input_lines(int(Path(__file__).name.split("_")[1].replace(".py", "")))[
        0
    ]


class RGB(StrEnum):
    r = "r"
    o = "o"
    y = "y"
    g = "g"
    b = "b"
    v = "v"


WAYPOINTS = [color for color in RGB]
POSITION_INDEX = {color: i for i, color in enumerate(WAYPOINTS)}
MOD = len(WAYPOINTS)


def _step_distance(curr, nxt) -> int:
    # Steps taken is a modulo around WAYPOINTS
    curr_index = POSITION_INDEX[curr]
    next_index = POSITION_INDEX[nxt]

    if next_index <= curr_index:
        steps = MOD - curr_index + next_index
    else:
        steps = next_index - curr_index

    return steps


def part1() -> Any:
    program = _read_input()
    total_steps = 0
    curr = RGB.r
    for nxt in program:
        total_steps += _step_distance(curr, nxt)
        curr = nxt

    return total_steps


def part2() -> Any:
    program = _read_input()

    # sort letters by index order
    counts = Counter(program)
    # We want to alternate furthest from current position

    curr = RGB.r
    total_steps = 0
    while counts:
        # Find letter greatest steps away
        max_steps = 0
        furthest = None
        for c in counts:
            steps = _step_distance(curr, c)
            if steps >= max_steps:
                max_steps = steps
                furthest = c

        total_steps += _step_distance(curr, furthest) + MOD * (counts[furthest] - 1)
        counts.pop(furthest)
        curr = furthest

    return total_steps


if __name__ == "__main__":
    p1 = part1()
    print(f"Part 1: {p1}")
    p2 = part2()
    print(f"Part 2: {p2}")
