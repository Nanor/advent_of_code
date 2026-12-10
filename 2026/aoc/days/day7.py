import re
from collections import defaultdict
from math import gcd
from typing import Self, override

from aoc.puzzle import Puzzle


class Statement:
    vars: list[tuple[str, int]]
    result: tuple[int, int]

    def __init__(self, vars: list[tuple[str, int]], result: tuple[int, int]):
        self.vars = vars
        self.result = result

    @classmethod
    def from_line(cls, line: str) -> Self:
        vars = []
        result = (0, 0)
        if m := re.search(r"(\w+) is at (\d+),(\d+)", line):
            l, x, y = m.groups()
            vars = [(l, 1)]
            result = (int(x), int(y))
        if m := re.search(r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)", line):
            l, x, y, a = m.groups()
            vars = [(l, 1), (a, -1)]
            result = (int(x), int(y))
        if m := re.search(r"(\w+) is between (\w+) and (\w+)", line):
            l, a, b = m.groups()
            vars = [(l, 2), (a, -1), (b, -1)]
            result = (0, 0)

        return cls(vars, result)

    @override
    def __repr__(self) -> str:
        return (
            " + ".join(f"{c} * {n}" for (n, c) in self.vars)
            + f" = ({self.result[0]}, {self.result[1]})"
        )

    def __mul__(self, m: int):
        return Statement(
            [(n, c * m) for n, c in self.vars], (self.result[0] * m, self.result[1] * m)
        )

    def simplify(self):
        div = gcd(*[v[1] for v in self.vars]) or 1
        if len(self.vars) and self.vars[0][1] < 0:
            div *= -1

        return Statement(
            [(n, c // div) for n, c in self.vars],
            (self.result[0] // div, self.result[1] // div),
        )

    def __add__(self, other: Self):
        vars: dict[str, int] = defaultdict(lambda: 0)
        for n, c in self.vars + other.vars:
            vars[n] += c

        return Statement(
            [(n, c) for n, c in vars.items() if c != 0],
            (self.result[0] + other.result[0], self.result[1] + other.result[1]),
        )

    def __getitem__(self, str: str) -> int:
        try:
            return next(v[1] for v in self.vars if v[0] == str)
        except StopIteration:
            raise KeyError

    def __contains__(self, str: str) -> bool:
        return any(v[0] == str for v in self.vars)

    @property
    def labels(self) -> set[str]:
        return {v[0] for v in self.vars}

    def remove_using(self, other: Self, target: str):
        return self * other[target] + other * self[target] * -1


class Day7(Puzzle):
    day: int = 7

    statements: list[Statement]

    @override
    def setup(self) -> None:
        self.statements = [Statement.from_line(l) for l in self.data.splitlines()]
        self.solve()

    def solve(self):
        while True:
            try:
                to_remove, statement = next(
                    (l, s)
                    for s in self.statements
                    for l in s.labels
                    if l != "SHOVEL" and l != "X"
                )
            except StopIteration:
                break

            self.statements = [
                s.remove_using(statement, to_remove).simplify() if to_remove in s else s
                for s in self.statements
            ]
            self.statements = [s for s in self.statements if len(s.vars) > 0]

    @override
    def part1(self) -> str:
        shovel = next(s for s in self.statements if "SHOVEL" in s).result
        return f"{shovel[0]!s},{shovel[1]!s}"

    @override
    def part2(self) -> str:
        x = next(s for s in self.statements if "X" in s).result
        return f"{x[0]!s},{x[1]!s}"
