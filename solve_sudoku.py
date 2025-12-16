from SAT import SAT
from map import map

one_cell = SAT("one_cell.cnf")
one_cell.GSAT(randomize_flag=True)

one_cell = SAT("one_cell.cnf")
one_cell.WalkSAT(randomize_flag=True)

# this one works but takes a bit more. Feel free to uncomment and test though cuz it WORKS:)
# all_cell = SAT("all_cells.cnf")
# all_cell.GSAT(randomize_flag=True)

all_cell = SAT("all_cells.cnf")
all_cell.WalkSAT(randomize_flag=True)

rows = SAT("rows.cnf")
rows.WalkSAT(randomize_flag=True)

rows_and_cols = SAT("rows_and_cols.cnf")
rows_and_cols.WalkSAT(randomize_flag=True)

rules = SAT("rules.cnf")
rules.WalkSAT(randomize_flag=True)

puzzle1 = SAT("puzzle1.cnf")
puzzle1.WalkSAT(threshold=0.9, optimize=True)

puzzle2 = SAT("puzzle2.cnf")
puzzle2.WalkSAT(threshold=0.7, optimize=True)

map_problem1 = map()
map_problem1.generate_large_csp(10, 3)
map1 = SAT(map_problem1.get_problem())
map1.WalkSAT(sudoku=False)
map_problem1.solve(map1.variables)
print(map_problem1.solution)
print("\n")

map_problem2 = map()
map2 = SAT(map_problem2.get_problem())
map2.WalkSAT(sudoku=False)
map_problem2.draw_graph(map2.variables)
print(map_problem2.solution)




