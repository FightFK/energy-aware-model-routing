def find_third_side(a, b):
    """
    Find the length of the third side of a right-angled triangle given two legs.
    
    Parameters:
        a (float or int): Length of one leg
        b (float or int): Length of the other leg
    
    Returns:
        float: Length of the hypotenuse
    
    Raises:
        ValueError: If either input is not positive
    """
    if a <= 0 or b <= 0:
        raise ValueError("Leg lengths must be positive numbers.")
    
    return (a ** 2 + b ** 2) ** 0.5

assert otherside_rightangle(7,8)==10.63014581273465
assert otherside_rightangle(3,4)==5
assert otherside_rightangle(7,15)==16.55294535724685