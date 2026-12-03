from typing import override

from aoc.puzzle import Puzzle


class Day3(Puzzle):
    day: int = 3

    grid: set[tuple[int, int]]
    width: int
    height: int

    @override
    def setup(self) -> None:
        self.width = 0
        self.height = 0
        self.grid = set()

        for y, row in enumerate(self.data.split("\n")):
            if not row.strip():
                continue
            for x, c in enumerate(row.strip()):
                if c == "#":
                    self.grid.add((x, y))

                self.width = max(x + 1, self.width)
            self.height = max(y + 1, self.height)

    def _is_square(self, x: int, y: int, dx: int, dy: int) -> bool:
        return (
            (x + dx, y - dy) in self.grid
            and (x + dy, y + dx) in self.grid
            and (x + dx + dy, y + dx - dy) in self.grid
        )

    def _is_aligned_square(self, x: int, y: int, size: int) -> bool:
        return self._is_square(x, y, size, 0)

    @override
    def part1(self) -> int:
        count = 0

        for x, y in self.grid:
            for size in range(1, min(self.width - x, self.height - y)):
                if self._is_aligned_square(x, y, size):
                    count += 1

        return count

    @override
    def part2(self) -> int:
        count = 0

        for x, y in self.grid:
            for dx in range(1, min(self.width - x, self.height - y)):
                for dy in range(min(self.width - x - dx, y + 1)):
                    if self._is_square(x, y, dx, dy):
                        count += 1

        return count
