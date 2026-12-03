from aoc.days.day3 import Day3


def test_sparse_grid_part_1():
    day = Day3("""#.#.#
    .....
    #.#.#
    .....
    #.#.#""")
    day.setup()

    assert day.part1() == 5
    
def test_full_grid_part_1():
    day = Day3("""#####
    #####
    #####
    #####
    #####""")
    day.setup()

    assert day.part1() == 30
    
def test_aligned_grid_part_2():
    day = Day3("""#..#..#
    .......
    .......
    #..#..#
    .......
    .......
    #..#..#""")
    day.setup()

    assert day.part2() == 6
    
def test_slanted_grid_part_2():
    day = Day3("""..#....
    ....#..
    .#....#
    ...#...
    #....#.
    ..#....
    ....#..""")
    day.setup()

    assert day.part2() == 6

def test_sparse_grid_part_2():
    day = Day3("""#.###
    .##.#
    ##.##
    .#.#.
    .##.#""")
    day.setup()

    assert day.part2() == 5
    
def test_full_grid_part_2():
    day = Day3("""#######
    #######
    #######
    #######
    #######
    #######
    #######""")
    day.setup()

    assert day.part2() == 196
