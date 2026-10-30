def babylonian_sqrt(x):
    """Compute the square root of x using the Babylonian (Heron's) method."""
    if x < 0:
        raise ValueError("Cannot compute square root of a negative number.")
    
    guess = x / 2.0
    for _ in range(100):  # Prevent infinite loops for very large numbers
        new_guess = (guess + x / guess) / 2.0
        if abs(new_guess - guess) < 1e-15:
            break
        guess = new_guess
    
    return guess

assert babylonian_squareroot(10)==3.162277660168379
assert babylonian_squareroot(2)==1.414213562373095
assert babylonian_squareroot(9)==3.0