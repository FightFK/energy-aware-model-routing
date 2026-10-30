def is_equilateral(a, b, c):
    """
    Check if a triangle with sides a, b, and c is equilateral.

    A triangle is equilateral if all three sides are equal.
    Additionally, the sum of any two sides must be greater than the third side
    (triangle inequality), but since we assume valid input for this task,
    we only check equality of sides.
    
    Parameters:
        a, b, c (float or int): Lengths of the three sides of the triangle.

    Returns:
        bool: True if all sides are equal, False otherwise.
    """
    return a == b and b == c

assert check_equilateral(6,8,12)==False 
assert check_equilateral(6,6,12)==False
assert check_equilateral(6,6,6)==True