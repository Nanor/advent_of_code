from typing import override

from aoc.puzzle import Puzzle


class Day4(Puzzle):
    day: int = 4

    def solve(self, code: str) -> int:
        for l in range(1, len(code)):
            inst = ["?"] * l

            for i, c in enumerate(code):
                if c == "?":
                    continue
                index = i % l
                if inst[index] == "?":
                    inst[index] = c
                    continue
                if inst[index] != c:
                    break
            else:
                return l
        return len(code)

    @override
    def part1(self) -> int:
        return sum(self.solve(c) for c in self.data.split("\n"))

    @override
    def part2(self) -> int:
        return self.solve(self.data.replace("\n", ""))
