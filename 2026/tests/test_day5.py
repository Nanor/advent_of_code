from aoc.days.day5 import Day5


def test_example_part_1():
    day = Day5("""[9] [*9] [/2] [1->9] [oct] [bksp]""")
    day.setup()
    assert day.part1() == 4268


def test_example_part_2():
    day = Day5("""[9] [*9] [/2] [1->9] [oct] [bksp]""")
    day.setup()
    assert day.part2() == 35332647
