from collections import defaultdict
from typing import override

from aoc.puzzle import Puzzle

ORDER = "roygbv"


class Day2(Puzzle):
    day: int = 2

    waypoints: list[int]

    @override
    def setup(self) -> None:
        self.waypoints = [ORDER.index(x) for x in self.data]

    @override
    def part1(self) -> int:
        distance = 0

        for point in self.waypoints:
            d = (point - distance) % 6
            distance += d if d > 0 else 6

        return distance

    @override
    def part2(self) -> int:
        counts: dict[int, int] = defaultdict(lambda: 0)
        for point in self.waypoints:
            counts[point] += 1

        return sum(counts.values()) * 6 - 5
