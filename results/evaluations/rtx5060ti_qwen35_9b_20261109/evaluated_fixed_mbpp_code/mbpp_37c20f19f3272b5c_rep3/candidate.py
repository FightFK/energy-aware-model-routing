def babylonian_sqrt(n, tolerance=1e-7, max_iterations=1000):
    if n < 0:
        raise ValueError("Cannot compute square root of a negative number.")
    if n == 0:
        return 0.0
    
    guess = n / 2.0
    for _ in range(max_iterations):
        new_guess = (guess + n / guess) / 2.0
        if abs(new_guess - guess) < tolerance:
            return new_guess
        guess = new_guess
    
    raise RuntimeError("Failed to converge within maximum iterations.")

assert babylonian_squareroot(10)==3.162277660168379
assert babylonian_squareroot(2)==1.414213562373095
assert babylonian_squareroot(9)==3.0