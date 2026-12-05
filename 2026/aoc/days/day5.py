import re
from functools import reduce
from itertools import product
from typing import Literal, override

from aoc.puzzle import Puzzle

type Button = (
    tuple[Literal["set"], int]
    | tuple[Literal["multiply"], int]
    | tuple[Literal["divide"], int]
    | tuple[Literal["replace"], int, int]
    | tuple[Literal["octal"]]
    | tuple[Literal["backspace"]]
)


class Day5(Puzzle):
    day: int = 5

    buttons: list[Button]

    @override
    def setup(self) -> None:
        self.buttons = []
        for b in self.data.split(" "):
            if m := re.search(r"\[(\d)\]", b):
                self.buttons.append(("set", int(m.group(1))))
            if m := re.search(r"\[\*(\d)\]", b):
                self.buttons.append(("multiply", int(m.group(1))))
            if m := re.search(r"\[/(\d)\]", b):
                self.buttons.append(("divide", int(m.group(1))))
            if m := re.search(r"\[(\d)->(\d)\]", b):
                self.buttons.append(("replace", int(m.group(1)), int(m.group(2))))
            if m := re.search(r"\[oct\]", b):
                self.buttons.append(("octal",))
            if m := re.search(r"\[bksp\]", b):
                self.buttons.append(("backspace",))

    @classmethod
    def press(cls, value: int, button: Button) -> int:
        if button[0] == "set":
            return value * 10 + button[1]
        if button[0] == "multiply":
            return value * button[1]
        if button[0] == "divide":
            return value // button[1]
        if button[0] == "replace":
            return int(str(value).replace(str(button[1]), str(button[2])))
        if button[0] == "octal":
            return int(oct(value)[2:])
        if button[0] == "backspace":
            return value // 10

    @override
    def part1(self) -> int:
        seqs = (
            [[b] for b in self.buttons]
            + list(product(self.buttons, repeat=2))
            + list(product(self.buttons, repeat=3))
        )

        results: set[int] = set()

        for seq in seqs:
            results.add(reduce(lambda acc, x: self.press(acc, x), seq, 0))

        return sum(results)

    @override
    def part2(self) -> int:
        found = {0}
        unchecked = {0}

        while len(unchecked):
            v = unchecked.pop()

            for button in self.buttons:
                new_v = self.press(v, button)
                if new_v not in found and new_v < 10000:
                    found.add(new_v)
                    unchecked.add(new_v)

        return sum(found)
