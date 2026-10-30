import math

def find_third_side(a, b):
    """
    Calculates the third side of a right-angled triangle given two sides.
    
    Parameters:
        a (float): Length of the first side.
        b (float): Length of the second side.
        
    Returns:
        float: Length of the third side.
        
    Raises:
        ValueError: If any input is negative or zero.
    """
    if a <= 0 or b <= 0:
        raise ValueError("Side lengths must be positive numbers.")
    
    c = math.sqrt(a**2 + b**2)
    return c

assert otherside_rightangle(7,8)==10.63014581273465
assert otherside_rightangle(3,4)==5
assert otherside_rightangle(7,15)==16.55294535724685