from collections import defaultdict
from functools import reduce
from typing import override

from aoc.puzzle import Puzzle


class Day1(Puzzle):
    day: int = 1

    counts: dict[int, int]
    ordered_ids: list[int]

    def __init__(self, data: str | None = None) -> None:
        super().__init__(data)

        self.counts = defaultdict(lambda: 0)

        for line in self.data.split("\n"):
            self.counts[int(line)] += 1

        self.ordered_ids = sorted(self.counts.keys(), key=lambda k: self.counts[k])

    @override
    def part1(self) -> int:
        return reduce(lambda a, b: a * b, self.ordered_ids[-3:])

    @override
    def part2(self) -> int:
        return reduce(lambda a, b: a * b, self.ordered_ids[:3])
