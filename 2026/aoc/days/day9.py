from typing import override

from aoc.puzzle import Puzzle

type Point = tuple[int, int]

BASE_TIMES: dict[str, int] = {
    "UD": 2,
    "LR": 3,
    "DR": 5,
    "DL": 7,
    "UR": 11,
    "UL": 13,
}


class Day9(Puzzle):
    day: int = 9

    board: dict[Point, str]
    width: int
    height: int

    unknowns: set[Point]
    inside: set[Point]
    outside: set[Point]

    @override
    def setup(self) -> None:
        self.board = {}
        for y, line in enumerate(self.data.splitlines()):
            for x, c in enumerate(line):
                self.board[(x, y)] = {
                    "#": "",
                    ".": "udlr",
                    "|": "UD",
                    "-": "LR",
                    "F": "DR",
                    "7": "DL",
                    "L": "UR",
                    "J": "UL",
                }[c]

        self.width = len(self.data.splitlines()[0])
        self.height = len(self.data.splitlines())

        self.unknowns = {
            (x, y) for x in range(1, self.width) for y in range(1, self.height)
        }
        self.outside = (
            {(x, 0) for x in range(self.width + 1)}
            | {(x, self.height) for x in range(self.width + 1)}
            | {(0, y) for y in range(self.height + 1)}
            | {(self.width, y) for y in range(self.height + 1)}
        )
        self.inside = set()

    def score(self) -> int:
        return sum(
            (BASE_TIMES[v] * (1 + x * 1000 + y)) if v in BASE_TIMES else 0
            for (x, y), v in self.board.items()
        )

    def make_connections(self) -> bool:
        changed = False
        for (x, y), v in self.board.items():
            if len(v) > 2:
                if "D" not in self.board.get((x, y - 1), "").upper():
                    v = v.replace("U", "").replace("u", "")
                if "U" not in self.board.get((x, y + 1), "").upper():
                    v = v.replace("D", "").replace("d", "")
                if "L" not in self.board.get((x + 1, y), "").upper():
                    v = v.replace("R", "").replace("r", "")
                if "R" not in self.board.get((x - 1, y), "").upper():
                    v = v.replace("L", "").replace("l", "")

                if "D" in self.board.get((x, y - 1), ""):
                    v = v.replace("u", "U")
                if "U" in self.board.get((x, y + 1), ""):
                    v = v.replace("d", "D")
                if "L" in self.board.get((x + 1, y), ""):
                    v = v.replace("r", "R")
                if "R" in self.board.get((x - 1, y), ""):
                    v = v.replace("l", "L")

                required = (
                    v.replace("u", "")
                    .replace("d", "")
                    .replace("l", "")
                    .replace("r", "")
                )
                if len(required) == 2:
                    v = required

            if len(v) == 2:
                v = v.upper()

            if self.board[(x, y)] != v:
                changed = True
                self.board[(x, y)] = v

        return changed

    def print(self):
        PRINT_VALUES = {
            "": " ",
            "UD": "┃",
            "LR": "━",
            "DR": "┏",
            "DL": "┓",
            "UR": "┗",
            "UL": "┛",
            "udlr": "┼",
            "uDlr": "╁",
            "Udlr": "╀",
            "udLr": "┽",
            "udlR": "┾",
            "udl": "┤",
            "uDl": "┧",
            "Udl": "┦",
            "udL": "┥",
            "udr": "├",
            "uDr": "┟",
            "Udr": "┞",
            "udR": "┝",
            "ulr": "┴",
            "Ulr": "┸",
            "ulR": "┶",
            "uLr": "┵",
            "dlr": "┬",
            "Dlr": "┰",
            "dlR": "┮",
            "dLr": "┭",
            "lR": "╼",
            "dl": "┐",
            "dL": "┑",
            "D": "╻",
            "Dr": "┎",
            "uR": "┕",
            "Ud": "╿",
        }
        for y in range(self.height):
            for x in range(self.width):
                v = self.board.get((x, y), "")
                print(PRINT_VALUES.get(v, v), end="")
            print("\n", end="")

    @override
    def part1(self) -> int:
        while self.make_connections():
            pass
        return self.score()

    def set_side(self, a: Point, b: Point, same: bool):
        for x, y in [(a, b), (b, a)]:
            for side, other in [
                (self.inside, self.outside),
                (self.outside, self.inside),
            ]:
                if x in side:
                    if same:
                        side.add(y)
                    else:
                        other.add(y)
                    self.unknowns -= {y}

    def set_same_side(self, a: Point, b: Point):
        self.set_side(a, b, True)

    def set_different_side(self, a: Point, b: Point):
        self.set_side(a, b, False)

    def colour_grid(self):
        while True:
            size = len(self.unknowns)
            for x, y in self.unknowns.copy():
                if "L" in self.board.get((x, y), ""):
                    self.set_different_side((x, y), (x, y + 1))
                elif "l" not in self.board.get((x, y), ""):
                    self.set_same_side((x, y), (x, y + 1))
                if "U" in self.board.get((x, y), ""):
                    self.set_different_side((x, y), (x + 1, y))
                elif "u" not in self.board.get((x, y), ""):
                    self.set_same_side((x, y), (x + 1, y))
                if "L" in self.board.get((x, y - 1), ""):
                    self.set_different_side((x, y), (x, y - 1))
                elif "l" not in self.board.get((x, y - 1), ""):
                    self.set_same_side((x, y), (x, y - 1))
                if "U" in self.board.get((x - 1, y), ""):
                    self.set_different_side((x, y), (x - 1, y))
                elif "u" not in self.board.get((x - 1, y), ""):
                    self.set_same_side((x, y), (x - 1, y))
            if len(self.unknowns) == size:
                break

    def is_same_side(self, a: Point, b: Point):
        for side in [self.inside, self.outside]:
            if a in side and b in side:
                return True
        return False

    def split_by_colour(self):
        for x in range(self.width):
            for y in range(self.height):
                if self.is_same_side((x, y), (x + 1, y)):
                    self.board[(x, y)] = self.board[(x, y)].replace("u", "")
                if self.is_same_side((x, y), (x - 1, y)):
                    self.board[(x - 1, y)] = self.board[(x - 1, y)].replace("u", "")
                if self.is_same_side((x, y), (x, y + 1)):
                    self.board[(x, y)] = self.board[(x, y)].replace("l", "")
                if self.is_same_side((x, y), (x, y - 1)):
                    self.board[(x, y - 1)] = self.board[(x, y - 1)].replace("l", "")

    def break_loops(self):
        for side in [self.inside, self.outside]:
            unchecked = side.copy()

            while len(unchecked) > 0:
                point = unchecked.pop()

                group = {point}
                unchecked_group = {point}
                borders: list[tuple[Point, Point]] = []

                while len(unchecked_group) > 0:
                    (x, y) = unchecked_group.pop()
                    if (x, y + 1) in side and (x, y + 1) not in group:
                        group.add((x, y + 1))
                        unchecked_group.add((x, y + 1))
                    if (x, y - 1) in side and (x, y - 1) not in group:
                        group.add((x, y - 1))
                        unchecked_group.add((x, y - 1))
                    if (x + 1, y) in side and (x + 1, y) not in group:
                        group.add((x + 1, y))
                        unchecked_group.add((x + 1, y))
                    if (x - 1, y) in side and (x - 1, y) not in group:
                        group.add((x - 1, y))
                        unchecked_group.add((x - 1, y))

                    if (x, y + 1) in self.unknowns:
                        borders.append(((x, y), (x, y + 1)))
                    if (x, y - 1) in self.unknowns:
                        borders.append(((x, y - 1), (x, y)))
                    if (x + 1, y) in self.unknowns:
                        borders.append(((x, y), (x + 1, y)))
                    if (x - 1, y) in self.unknowns:
                        borders.append(((x - 1, y), (x, y)))

                unchecked -= group

                if len(borders) == 1:
                    [((x1, y1), (x2, _y2))] = borders
                    if x1 == x2:
                        self.board[(x1, y1)] = self.board[(x1, y1)].replace("l", "")
                    else:
                        self.board[(x1, y1)] = self.board[(x1, y1)].replace("u", "")

    @override
    def part2(self) -> int:
        while True:
            self.colour_grid()
            self.split_by_colour()
            self.break_loops()
            changed = False
            while self.make_connections():
                changed = True

            if not changed:
                return self.score()
