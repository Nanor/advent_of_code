import re
from functools import reduce
from typing import override

from z3 import Real, Solver

from aoc.puzzle import Puzzle

type Statement = list[int | tuple[int, str]]


def invert(x: int | tuple[int, str]) -> int | tuple[int, str]:
    if type(x) is int:
        return -x
    if type(x) is tuple:
        return (-x[0], x[1])
    raise TypeError()


class Day7(Puzzle):
    day: int = 7

    statements: list[Statement]
    values: dict[str, int]

    def parse(self):
        self.statements = []

        for line in self.data.splitlines():
            if m := re.search(r"(\w+) is at (\d+),(\d+)", line):
                l, x, y = m.groups()
                self.statements.append([(-1, f"{l}_x"), int(x)])
                self.statements.append([(-1, f"{l}_y"), int(y)])
            if m := re.search(r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)", line):
                l, x, y, a = m.groups()
                self.statements.append([(-1, f"{l}_x"), int(x), (1, f"{a}_x")])
                self.statements.append([(-1, f"{l}_y"), int(y), (1, f"{a}_y")])
            if m := re.search(r"(\w+) is between (\w+) and (\w+)", line):
                l, a, b = m.groups()
                self.statements.append([(-2, f"{l}_x"), (1, f"{a}_x"), (1, f"{b}_x")])
                self.statements.append([(-2, f"{l}_y"), (1, f"{a}_y"), (1, f"{b}_y")])

    # def replace(self, x: tuple[int, str], y: tuple[int, str]):
    #     primary = x[1] if (x[1] == "X_x" or x[1] == "X_y") else y[1]
    #     secondary = x[1] if primary is y[1] else y[1]

    #     sign = 1 if x[0] == y[0] else -1

    #     for i, s in enumerate(self.statements):
    #         self.statements[i] = [
    #             (a[0] * sign, primary) if type(a) is tuple and a[1] == secondary else a
    #             for a in s
    #         ]

    # def solve(self):
    #     values: dict[str, int] = {}

    #     for count in range(10):
    #         for s in self.statements:
    #             if len(s) == 2:
    #                 try:
    #                     x = next(a for a in s if type(a) is tuple)
    #                     y = next(a for a in s if type(a) is int)
    #                     values[x[1]] = -1 * y // x[0]
    #                 except StopIteration:
    #                     pass

    #                 [s1, s2] = s
    #                 if type(s1) is tuple and type(s2) is tuple:  # noqa: SIM102
    #                     if s1[0] == s2[0] or s1[0] == -s2[0]:
    #                         self.replace(s1, (-s2[0], s2[1]))

    #         for i, s in enumerate(self.statements):
    #             self.statements[i] = [
    #                 values[a[1]] * a[0] if type(a) is tuple and a[1] in values else a
    #                 for a in s
    #             ]

    #         for i, s in enumerate(self.statements):
    #             numbers = sum(x for x in s if type(x) is int)
    #             unknowns: dict[str, int] = defaultdict(lambda: 0)
    #             for x in s:
    #                 if type(x) is tuple:
    #                     unknowns[x[1]] += x[0]

    #             self.statements[i] = (
    #                 [(unknowns[l], l) for l in sorted(unknowns) if unknowns[l]]
    #             ) + [numbers]

    #         for s1 in self.statements:
    #             for s2 in self.statements:
    #                 if (
    #                     s1 != s2
    #                     and len(s1) == len(s2)
    #                     and len(s1) > 2
    #                     and len(set(s1) & set(s2)) + 1 == len(s1)
    #                 ):
    #                     (x,) = set(s1) - set(s2)
    #                     (y,) = set(s2) - set(s1)

    #                     if type(x) is tuple and type(y) is int:
    #                         values[x[1]] = y // x[0]
    #                     elif (
    #                         type(x) is tuple
    #                         and type(y) is tuple
    #                         and (x[0] == y[0] or x[0] == -y[0])
    #                     ):
    #                         self.replace(x, y)

    #         if count > 20:
    #             new_statements: list[Statement] = []
    #             for s in self.statements:
    #                 if len(s) == 3:
    #                     var = next(x for x in s if type(x) is tuple)
    #                     stat = list(s)

    #                     if var[1] in ["X_x", "X_y", "SHOVEL_x", "SHOVEL_y"]:
    #                         continue

    #                     for i, s2 in enumerate(self.statements):
    #                         if var in s2:
    #                             new_statements.append(s2 + [invert(x) for x in stat])
    #                         if (-var[0], var[1]) in s2:
    #                             new_statements.append(s2 + stat)
    #             self.statements += new_statements

    #         # if count > 50:
    #         #     still_unknowns = {
    #         #         x[1] for s in self.statements for x in s if type(x) is tuple
    #         #     }

    #         #     try:
    #         #         random_value = (still_unknowns - {"X_x", "X_y"}).pop()
    #         #         values[random_value] = randint(100, 100000)
    #         #         print(random_value)
    #         #     except KeyError:
    #         #         pass

    #         self.statements = reduce(
    #             lambda acc, s: acc if s in acc else acc + [s],
    #             self.statements,
    #             self.statements[:0],
    #         )

    #     with open("out.log", mode="w") as fout:
    #         for s in self.statements:
    #             print(s, file=fout)
    #         for x, y in values.items():
    #             print(x, "=", y, file=fout)

    #     self.values = values

    @override
    def setup(self) -> None:
        self.parse()

    @override
    def part1(self) -> str | int:
        labels = {x[1] for s in self.statements for x in s if type(x) is tuple}
        variables = {x: Real(x) for x in labels}

        solver = Solver()
        for s in self.statements:
            solver.add(
                0
                == reduce(
                    lambda acc, x: acc + x,
                    [x if type(x) == int else x[0] * variables[x[1]] for x in s],
                    0,
                )
            )

        return f"{next(solver.solutions(variables['SHOVEL_x']))!s},{next(solver.solutions(variables['SHOVEL_y']))!s}"

    @override
    def part2(self) -> str:
        labels = {x[1] for s in self.statements for x in s if type(x) is tuple}

        variables = {x: Real(x) for x in labels}

        solver = Solver()
        for s in self.statements:
            solver.add(
                0
                == reduce(
                    lambda acc, x: acc + x,
                    [x if type(x) == int else x[0] * variables[x[1]] for x in s],
                    0,
                )
            )

        return f"{next(solver.solutions(variables['X_x']))!s},{next(solver.solutions(variables['X_y']))!s}"
