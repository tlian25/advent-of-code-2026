from typing import Any
from pathlib import Path

from utils.inputs import read_input_lines
from collections import defaultdict
from itertools import combinations, permutations


TREE = "#"


def _read_input() -> list[str]:
    # Use own filename to part day number and read input
    l = read_input_lines(int(Path(__file__).name.split("_")[1].replace(".py", "")))
    grid = [[x for x in row] for row in l]
    return grid


class Grid:
    def __init__(self, raw_grid: list[list[str]]) -> None:
        self._grid = raw_grid
        self.trees = set()

        for r in range(len(raw_grid)):
            for c in range(len(raw_grid[0])):
                if raw_grid[r][c] == TREE:
                    self.trees.add((r, c))

    def find_square(self, start, nextcorner) -> bool:
        side = nextcorner[1] - start[1]

        # Check botleft
        if (start[0] + side, start[1]) not in self.trees:
            return False

        # Check botright
        if (nextcorner[0] + side, nextcorner[1]) not in self.trees:
            return False

        return True

    def find_rotated_square(self, start, nextcorner) -> bool:
        dr, dc = nextcorner[0] - start[0], nextcorner[1] - start[1]

        # Check botleft
        botleft = (nextcorner[0] + dc, nextcorner[1] - dr)
        botright = (botleft[0] - dr, botleft[1] - dc)

        if botleft in self.trees and botright in self.trees:
            return True

        return False


def part1() -> Any:
    raw_grid = _read_input()
    g = Grid(raw_grid)
    # Find squares
    # For every tree, loop through every tree to the right and right underneath to see if the right bottom corner is also a tree

    square_count = 0
    for tree1, tree2 in permutations(g.trees, 2):
        # ensure tree1 always to the left of tree2
        if tree1[0] != tree2[0] or tree1[1] <= tree2[1]:
            continue

        if g.find_square(tree1, tree2):
            square_count += 1

    return square_count


def part2() -> Any:
    raw_grid = _read_input()
    g = Grid(raw_grid)
    square_count = 0
    for tree1, tree2 in permutations(g.trees, 2):
        # Ensure tree1 is always to the left and either above or equal to tree 2
        # Tree1 will be topleft corner and tree2 will be topright corner
        if tree1[0] > tree2[0] or tree1[1] >= tree2[1]:
            continue

        if g.find_rotated_square(tree1, tree2):
            square_count += 1

    return square_count


if __name__ == "__main__":
    p1 = part1()
    print(f"Part 1: {p1}")
    p2 = part2()
    print(f"Part 2: {p2}")
