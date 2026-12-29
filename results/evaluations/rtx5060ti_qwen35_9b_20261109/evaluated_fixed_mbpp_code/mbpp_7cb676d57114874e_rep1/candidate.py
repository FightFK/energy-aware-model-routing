def find_third_side(a, b):
    """
    Calculates the third side of a right-angled triangle given two sides.
    
    If the hypotenuse is provided (larger value), it calculates one of the legs.
    If a leg and the hypotenuse are provided, it calculates the other leg.
    If two legs are provided, it calculates the hypotenuse.
    
    Parameters:
    a (float): Length of first side
    b (float): Length of second side
    
    Returns:
    float: Length of the third side
    
    Raises:
    ValueError: If inputs are invalid or result is not real
    """
    if a <= 0 or b <= 0:
        raise ValueError("Side lengths must be positive numbers.")
    
    # Determine which is the hypotenuse based on magnitude
    # In a right triangle, the hypotenuse is always the longest side.
    # If we are given two sides and need the third:
    # Case 1: Both are legs -> c = sqrt(a^2 + b^2)
    # Case 2: One is leg, one is hypotenuse -> other_leg = sqrt(hyp^2 - leg^2)
    
    if a > b:
        hypotenuse_candidate = a
        leg_candidate = b
    else:
        hypotenuse_candidate = b
        leg_candidate = a
    
    # We assume the larger input is the hypotenuse unless specified otherwise.
    # However, to be robust, we check if the smaller squared + unknown^2 = larger^2
    # But since we don't know which role they play without more context, 
    # standard convention for "find third side" with two inputs usually implies:
    # If both are legs, find hypotenuse. If one is hyp, find leg.
    # Since we can't distinguish automatically without user input type,
    # we will assume the larger value is the hypotenuse if they differ significantly,
    # OR simply calculate based on Pythagoras: c = sqrt(|a^2 - b^2|) if one is hyp, 
    # or c = sqrt(a^2 + b^2) if both are legs.
    
    # To make this function deterministic and useful without extra flags:
    # We will assume the two inputs are the known sides.

assert otherside_rightangle(7,8)==10.63014581273465
assert otherside_rightangle(3,4)==5
assert otherside_rightangle(7,15)==16.55294535724685