import re
from collections import defaultdict
from itertools import combinations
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

    def solve(self, values: dict[str, tuple[int, int]]) -> bool:
        if len(self.vars) == 1:
            [(name, coeff)] = self.vars
            values[name] = (self.result[0] // coeff, self.result[1] // coeff)
            return True
        return False

    def replace(self, values: dict[str, tuple[int, int]]):
        new_vars: list[tuple[str, int]] = []
        for var in self.vars:
            if var[0] in values:
                self.result = (
                    self.result[0] - var[1] * values[var[0]][0],
                    self.result[1] - var[1] * values[var[0]][1],
                )
            else:
                new_vars.append(var)

        self.vars = new_vars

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

    def __add__(self, other: Self):
        vars: dict[str, int] = defaultdict(lambda: 0)
        for n, c in self.vars + other.vars:
            vars[n] += c

        new_vars = [(n, vars[n]) for n in sorted(vars.keys()) if vars[n] != 0]
        a = self.result[0] + other.result[0]
        b = self.result[1] + other.result[1]

        div = gcd(*[x for x in [*[v[1] for v in new_vars], a, b] if x != 0]) or 1
        if len(new_vars) and new_vars[0][1] < 0:
            div *= -1

        return Statement(
            [(n, c // div) for n, c in new_vars],
            (a // div, b // div),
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


class Day7(Puzzle):
    day: int = 7

    statements: list[Statement]
    values: dict[str, tuple[int, int]]
    labels: set[str]

    @override
    def setup(self) -> None:
        self.statements = [Statement.from_line(l) for l in self.data.splitlines()]
        self.values = {}
        self.labels = set()
        for s in self.statements:
            self.labels |= s.labels

    def find_values(self):
        while True:
            length = len(self.statements)
            self.statements = [s for s in self.statements if not s.solve(self.values)]
            for s in self.statements:
                s.replace(self.values)
            self.statements = [s for s in self.statements if len(s.vars) > 0]
            if length == len(self.statements):
                break

    @override
    def part1(self) -> str:
        while "SHOVEL" not in self.values:
            self.find_values()

        shovel = self.values["SHOVEL"]
        return f"{shovel[0]!s},{shovel[1]!s}"

    @override
    def part2(self) -> str:
        while "X" not in self.values:
            for label in self.labels:
                s = [s for s in self.statements if label in s]

                if len(s) >= 2:
                    for s1, s2 in combinations(s, 2):
                        new_s = s1 * s2[label] + s2 * s1[label] * -1
                        if len(new_s.labels) <= min(len(s1.labels), len(s2.labels)):
                            self.statements.append(new_s)

            self.statements = list(set(self.statements))

            while True:
                try:
                    s1 = next(s for s in self.statements if len(s.vars) == 2)
                    to_remove = next(l for l in s1.labels if l != "X")

                    for i, s2 in enumerate(self.statements):
                        if to_remove in s2:
                            new_s = s1 * s2[to_remove] + s2 * s1[to_remove] * -1
                            self.statements[i] = new_s

                except StopIteration:
                    break

            self.find_values()

        x = self.values["X"]
        return f"{x[0]!s},{x[1]!s}"
