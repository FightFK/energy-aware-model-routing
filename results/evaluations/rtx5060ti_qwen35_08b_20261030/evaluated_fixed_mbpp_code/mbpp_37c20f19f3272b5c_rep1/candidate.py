def sqrt_babylonian(x):
    """
    Compute the square root of x using the Babylonian (Heron's) method.
    
    Parameters:
        x (float or int): Non-negative number to compute the square root of.
    
    Returns:
        float: The square root of x rounded to 10 decimal places.
    
    Raises:
        ValueError: If x is negative.
    """
    if x < 0:
        raise ValueError("Cannot compute the square root of a negative number.")
    
    # Initialize approximation with the initial guess (x / 2)
    x = x / 2
    
    # Iterate until convergence
    while True:
        new_x = (x + x / x) / 2
        if abs(new_x - x) < 1e-10:
            break
        x = new_x

    return round(x, 10)

assert babylonian_squareroot(10)==3.162277660168379
assert babylonian_squareroot(2)==1.414213562373095
assert babylonian_squareroot(9)==3.0