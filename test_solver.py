from solver import analyse

# Three pours: B to the empty bottle, R onto R, then B onto B
assert analyse([["R", "B"], ["B", "R"], []], capacity=2)["min_pours"] == 3

# Already solved: zero pours and no dead ends
result = analyse([["R", "R"], ["B", "B"], []], capacity=2)
assert result["min_pours"] == 0
assert result["first_move_traps"] == 0.0
assert result["dead_end_ratio"] == 0.0

# 1 of 3 first pours is a trap: R into the empty bottle strands B and R alone
assert analyse([["B", "G"], ["B", "R"], ["R", "G"], []], capacity=2)["first_move_traps"] == 1 / 3

# No free space: no pour is possible, so the level can't be solved
result = analyse([["R", "B"], ["B", "R"]], capacity=2)
assert not result["solvable"]
assert result["dead_end_ratio"] == 1.0

print("All tests passed")
