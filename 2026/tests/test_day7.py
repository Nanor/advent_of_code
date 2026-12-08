from aoc.days.day7 import Day7


# def test_example_part_1():
#     day = Day7("""A is at 10606,13707
# B is +17,-161 from A
# C is -91,+60 from D
# E is at 10379,13888
# G is +0,-0 from H
# SHOVEL is between F and C
# F is at 9960,13817
# D is between E and B""")
#     day.setup()
#     assert day.part1() == "10185,13797"


# def test_example_part_2_1():
#     day = Day7("""A is at 0,0
# D is at 2,0
# A is between B and C
# D is between B and X
# C is between D and X""")
#     day.setup()

#     assert day.values["X_y"] == 0


# def test_example_part_2_2():
#     day = Day7("""A is at 0,0
# A is between B and F
# C is +1,+1 from B
# D is between C and E
# E is +1,+1 from F""")
#     day.setup()

#     assert day.values["D_x"] == 1
#     assert day.values["D_y"] == 1


# def test_example_part_2_3():
#     day = Day7("""A is at 0,0
# D is at 2,0
# A is between B and C
# D is between B and E
# C is between D and E""")
#     day.setup()
#     # print("***")
#     print(*day.statements, sep="\n")
#     print(day.values)

#     assert day.values["D_x"] == 1
#     assert day.values["D_y"] == 1
