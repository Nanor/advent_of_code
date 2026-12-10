from bisect import insort
from dataclasses import dataclass
from functools import reduce
from typing import Literal, override

from aoc.puzzle import Puzzle

type Point = tuple[int, int]


DIRECTIONS: list[Literal["U", "D", "L", "R"]] = ["U", "D", "L", "R"]


@dataclass
class Region:
    walls: set[Point]
    robots: list[Point]
    shelters: list[Point]
    distances: dict[Point, int]

    def __init__(self, data: str):
        self.walls = set()
        self.robots = []
        self.shelters = []
        for y, line in enumerate(data.splitlines()):
            for x, c in enumerate(line):
                if c == "#":
                    self.walls.add((x, y))
                if c == "@":
                    self.robots.append((x, y))
                if c == "S":
                    self.shelters.append((x, y))

        self.distances = {}
        self.get_distances()

    def get_distances(self):
        to_check = self.shelters.copy()
        self.distances = {p: 0 for p in to_check}

        while len(to_check) > 0:
            x, y = to_check.pop(0)

            dist = self.distances[(x, y)] + 1
            for p in [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]:
                if p not in self.walls and (
                    p not in self.distances or self.distances[p] > dist
                ):
                    self.distances[p] = dist
                    to_check.append(p)

    def part1(self):
        return sum(self.distances[r] for r in self.robots)

    def move(
        self, state: frozenset[Point], dir: Literal["U", "D", "L", "R"]
    ) -> frozenset[Point]:
        new_state: list[Point] = []
        for s in state:
            s2 = s
            if dir == "U":
                s2 = (s[0], s[1] - 1)
            if dir == "D":
                s2 = (s[0], s[1] + 1)
            if dir == "L":
                s2 = (s[0] - 1, s[1])
            if dir == "R":
                s2 = (s[0] + 1, s[1])
            new_state.append(s2 if s2 not in self.walls else s)
        return frozenset(new_state)

    def guess_score(self, state: frozenset[Point]) -> int:
        return max(self.distances[r] for r in state)

    def part2(self) -> int:
        start = frozenset(self.robots)
        end = frozenset(self.shelters)

        open_set: list[frozenset[Point]] = [start]
        g_score: dict[frozenset[Point], int] = {start: 0}
        f_score: dict[frozenset[Point], int] = {start: self.guess_score(start)}

        while len(open_set) > 0:
            current = open_set.pop()

            if current == end:
                return g_score[end]

            new_g_score = g_score[current] + 1
            for dir in DIRECTIONS:
                new_state = self.move(current, dir)

                if new_state not in g_score or new_g_score < g_score[new_state]:
                    g_score[new_state] = new_g_score
                    f_score[new_state] = new_g_score + self.guess_score(new_state)
                    insort(open_set, new_state, key=lambda x: -f_score[x])

        raise ValueError


class Day10(Puzzle):
    day: int = 10

    regions: list[Region]

    @override
    def setup(self) -> None:
        self.regions = [Region(d) for d in self.data.split("\n\n")]

    @override
    def part1(self) -> int:
        return reduce(lambda acc, x: acc * x.part1(), self.regions, 1)

    @override
    def part2(self) -> int:
        return reduce(lambda acc, x: acc * x.part2(), self.regions, 1)
