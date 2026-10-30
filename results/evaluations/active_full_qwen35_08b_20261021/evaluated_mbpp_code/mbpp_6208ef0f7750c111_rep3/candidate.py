def are_opposite_sign(a, b):
    """Check if two integers have opposite signs."""
    return (a > 0 and b < 0) or (a < 0 and b > 0)

assert opposite_Signs(1,-2) == True
assert opposite_Signs(3,2) == False
assert opposite_Signs(-10,-10) == False