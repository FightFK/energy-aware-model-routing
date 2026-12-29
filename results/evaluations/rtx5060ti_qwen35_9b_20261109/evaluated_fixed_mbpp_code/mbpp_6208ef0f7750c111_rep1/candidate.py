def have_opposite_signs(a, b):
    return (a > 0 and b < 0) or (a < 0 and b > 0)

assert opposite_Signs(1,-2) == True
assert opposite_Signs(3,2) == False
assert opposite_Signs(-10,-10) == False