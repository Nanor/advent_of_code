import re
from typing import Literal, cast, override

from aoc.puzzle import Puzzle


class Day11(Puzzle):
    day: int = 11

    lines: list[
        tuple[Literal["+", "-"], int, Literal["<", ">"], int]
        | tuple[Literal["+", "-"], int, None, None]
    ]

    @override
    def setup(self) -> None:
        self.lines = []

        for line in self.data.splitlines():
            if m := re.search(r"acc = acc \+ (-?\d+)(?: if acc ([<>]) (-?\d+))?", line):
                a, cond, b = m.groups()
                self.lines.append(("+", int(a), cond, int(b) if b else None))  # pyright: ignore[reportArgumentType]
            if m := re.search(r"acc = (-?\d+) - acc(?: if acc ([<>]) (-?\d+))?", line):
                a, cond, b = m.groups()
                self.lines.append(("-", int(a), cond, int(b) if b else None))  # pyright: ignore[reportArgumentType]

    @override
    def part1(self) -> int:
        acc = 2026

        for line in self.lines:
            t, a, cond, b = line
            if (
                cond is None
                or b is None
                or cond == "<"
                and acc < b
                or cond == ">"
                and acc > b
            ):
                if t == "+":
                    acc += a
                else:
                    acc = a - acc

        return acc

    @classmethod
    def merge(
        cls, a: tuple[int, int], b: tuple[int, int]
    ) -> tuple[tuple[int, int], tuple[int, int] | None]:
        if a[1] < b[0]:
            return (a, b)

        return ((a[0], max(a[1], b[1])), None)

    @override
    def part2(self) -> int:
        values: list[tuple[int, int]] = [(2026, 2026 + 1)]

        for i in range(len(self.lines) - 1, -1, -1):
            line = self.lines[i]
            if line[2] is None:
                t, a, _, _ = line
                if t == "+":
                    values = [(v[0] - a, v[1] - a) for v in values]
                else:
                    values = [(a - v[1] + 1, a - v[0] + 1) for v in values]
                continue

            t, a, cond, b = line

            new_values: list[tuple[int, int]] = []

            for v in values:
                if t == "+":
                    new_v = (v[0] - a, v[1] - a)
                else:
                    new_v = (a - v[1] + 1, a - v[0] + 1)

                if v[0] <= b < v[1]:
                    if cond == "<" and b < v[1]:
                        new_values.append((b, v[1]))
                    if cond == ">" and v[0] < b + 1:
                        new_values.append((v[0], b + 1))
                else:
                    if (cond == "<") != (v[0] < b):
                        new_values.append(v)
                if new_v[0] <= b < new_v[1]:
                    if cond == ">" and b + 1 < new_v[1]:
                        new_values.append((b + 1, new_v[1]))
                    if cond == "<" and new_v[0] < b:
                        new_values.append((new_v[0], b))
                else:
                    if (cond == "<") == (new_v[0] < b):
                        new_values.append(new_v)

            new_values.sort(key=lambda x: x[0])
            new_values_2 = cast(
                list[tuple[int, int] | None],
                new_values,
            )

            for j in range(len(new_values_2)):
                if new_values_2[j] is None:
                    continue
                for k in range(j + 1, len(new_values_2)):
                    a = new_values_2[j]
                    b = new_values_2[k]
                    if a is None or b is None:
                        continue

                    if a[1] < b[0]:
                        break

                    new_values_2[j], new_values_2[k] = self.merge(a, b)

            values = [v for v in new_values_2 if v is not None and v[0] < v[1]]

        return sum(v[1] - v[0] for v in values)
