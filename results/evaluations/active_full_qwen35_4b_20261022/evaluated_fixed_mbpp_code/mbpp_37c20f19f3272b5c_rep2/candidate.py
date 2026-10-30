def compute_square_root(n, tolerance=1e-9, max_iterations=1000):
    if n < 0:
        raise ValueError("Cannot compute square root of a negative number.")
    if n == 0:
        return 0.0
    
    x = n
    for _ in range(max_iterations):
        x_new = (x + n / x) / 2
        if abs(x_new - x) < tolerance:
            return x_new
        x = x_new
    raise RuntimeError("Failed to converge within max iterations.")

assert babylonian_squareroot(10)==3.162277660168379
assert babylonian_squareroot(2)==1.414213562373095
assert babylonian_squareroot(9)==3.0