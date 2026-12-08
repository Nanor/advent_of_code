from aoc.days.day8 import Day8


def test_example_part_1():
    day = Day8("""Seed: abcde
Password start: 60
Password length: 8""")
    day.setup()
    assert day.part1() == "dceacbed"
    
def test_example_part_2():
    day = Day8("""Seed: abcde
Password start: 60
Password length: 8""")
    day.setup()
    assert day.part2() == "edebcaac"
