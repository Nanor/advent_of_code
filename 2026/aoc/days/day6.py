from collections import defaultdict
from functools import reduce
from typing import override

from aoc.puzzle import Puzzle

type Point = tuple[int, int]


def neighbours(p: Point) -> set[Point]:
    return {
        (p[0] + 1, p[1]),
        (p[0] - 1, p[1]),
        (p[0], p[1] + 1),
        (p[0], p[1] - 1),
    }


class InvalidStateError(Exception):
    pass


class Day6(Puzzle):
    day: int = 6

    connections: dict[int, set[int]]
    locations: dict[int, Point]

    @override
    def setup(self) -> None:
        self.connections = defaultdict(set)

        for line in self.data.splitlines():
            l, r = line.split("-")
            rs = r.split(",")

            left = int(l)
            rights = [int(r) for r in rs]

            for right in rights:
                self.connections[left].add(right)
                self.connections[right].add(left)

        initial_locations = {
            1: (47, 30),
            2: (29, 59),
            3: (56, 35),
        }
        to_check = self.connections[1] | self.connections[2] | self.connections[3]
        self.locations = self.place(initial_locations, to_check)

    def get_options(self, locations: dict[int, Point], p: int) -> list[Point]:
        placed = [x for x in self.connections[p] if x in locations]
        return [
            x
            for x in reduce(
                lambda acc, x: acc & neighbours(locations[x]),
                placed,
                neighbours(locations[placed[0]]),
            )
            if x not in locations.values()
        ]

    def place(
        self, locations: dict[int, Point], to_check: set[int]
    ) -> dict[int, Point]:
        locations = locations.copy()
        to_check = to_check.copy()

        for p in to_check.copy():
            options = self.get_options(locations, p)

            if len(options) == 0:
                raise InvalidStateError()

            if len(options) == 1:
                locations[p] = options[0]
                to_check.remove(p)
                for x in self.connections[p]:
                    if x not in locations and x not in to_check:
                        to_check.add(x)

        if len(to_check) == 0:
            return locations

        p = to_check.pop()
        options = self.get_options(locations, p)

        for option in options:
            try:
                new_l = {**locations, p: option}
                new_to_check = to_check.copy()
                for x in self.connections[p]:
                    if x not in new_l and x not in new_to_check:
                        new_to_check.add(x)

                return self.place(new_l, new_to_check)
            except InvalidStateError:
                pass

        raise InvalidStateError()

    @override
    def part1(self) -> int:
        min_x = min(p[0] for p in self.locations.values())
        max_x = max(p[0] for p in self.locations.values())
        min_y = min(p[1] for p in self.locations.values())
        max_y = max(p[1] for p in self.locations.values())

        center = ((min_x + max_x) / 2, (min_y + max_y) / 2)

        return next(p for p in self.locations if self.locations[p] == center)

    @override
    def part2(self) -> str:
        point = self.locations[2026]
        return f"{point[0]!s},{point[1]!s}"
