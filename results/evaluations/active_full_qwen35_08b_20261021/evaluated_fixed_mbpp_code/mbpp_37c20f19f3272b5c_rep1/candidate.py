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
    
    # Initialize approximation with the midpoint between 0 and x
    guess = (x + 1) / 2
    
    # Iterate until the difference between successive approximations is less than a tolerance
    tolerance = 1e-10
    max_iterations = 1000
    
    for _ in range(max_iterations):
        new_guess = ((x + guess) / (2 * guess))
        
        if abs(new_guess - guess) < tolerance:
            break
        
        guess = new_guess
    
    return round(guess, 10)

assert babylonian_squareroot(10)==3.162277660168379
assert babylonian_squareroot(2)==1.414213562373095
assert babylonian_squareroot(9)==3.0