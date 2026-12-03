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
            distance += (point - distance) % 6 or 6

        return distance

    @override
    def part2(self) -> int:
        return len(self.waypoints) * 6 - 5
