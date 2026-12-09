from aoc.days.day9 import Day9


def test_example_part_1_1():
    day = Day9("""...#..
......
F...F.
L..7..
......
...#..""")
    day.setup()
    assert day.part1() == 290521


def test_example_part_1_2():
    day = Day9("""F-7
|#|
L-J""")
    day.setup()
    assert day.part1() == 50104


def test_example_part_1_3():
    day = Day9("""..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........""")
    day.setup()
    assert day.part1() == 1853455


def test_example_part_2_1():
    day = Day9("""...#..
......
F...F.
L..7..
......
...#..""")
    day.setup()
    assert day.part2() == 662985


def test_example_part_2_3():
    day = Day9("""..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........""")
    day.setup()
    assert day.part2() == 2663193
