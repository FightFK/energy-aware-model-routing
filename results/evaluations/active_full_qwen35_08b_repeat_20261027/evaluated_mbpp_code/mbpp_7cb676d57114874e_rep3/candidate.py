import math

def find_third_side(a, b):
    """
    Given two sides of a right-angled triangle, find the length of the third side.
    
    Args:
        a (float): Length of one leg of the right triangle.
        b (float): Length of the other leg of the right triangle.
    
    Returns:
        float: The length of the hypotenuse (third side).
    
    Raises:
        ValueError: If either input is not a positive number.
    """
    if a <= 0 or b <= 0:
        raise ValueError("Both sides must be positive numbers.")
    
    # Calculate the third side using Pythagorean theorem: c = sqrt(a^2 + b^2)
    return math.sqrt(a**2 + b**2)

assert otherside_rightangle(7,8)==10.63014581273465
assert otherside_rightangle(3,4)==5
assert otherside_rightangle(7,15)==16.55294535724685