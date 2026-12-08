import math
import re
from typing import override

from aoc.puzzle import Puzzle


class Day8(Puzzle):
    day: int = 8

    seed: str
    start: int
    length: int

    @override
    def setup(self) -> None:
        if m := re.search(r"Seed: (\w+)", self.data):
            self.seed = m.group(1)
        if m := re.search(r"Password start: (\d+)", self.data):
            self.start = int(m.group(1))
        if m := re.search(r"Password length: (\d+)", self.data):
            self.length = int(m.group(1))

    def get_letter(self, index: int) -> str:
        if index - 1 < len(self.seed):
            return self.seed[index - 1]

        step = math.ceil(math.sqrt(2 * (index - len(self.seed)) + 0.25) - 0.5)
        return self.get_letter((step * (3 + step) // 2) - index + len(self.seed))

    def get_password(self, start: int, length: int) -> str:
        return "".join(self.get_letter(i) for i in range(start, start + length))

    @override
    def part1(self) -> str:
        return self.get_password(self.start, self.length)

    @override
    def part2(self) -> str:
        return self.get_password(self.start + 100000000000000, self.length)
