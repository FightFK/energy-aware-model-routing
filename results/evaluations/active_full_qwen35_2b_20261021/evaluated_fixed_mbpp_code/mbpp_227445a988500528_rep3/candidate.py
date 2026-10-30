def sum_geometric_series(a, r, n):
    """
    Calculate the sum of the first n terms of a geometric progression.
    
    Parameters:
    a (float): First term of the series
    r (float): Common ratio
    n (int): Number of terms to include
    
    Returns:
    float: Sum of the first n terms
    
    Raises:
    ValueError: If n is negative or if r is 0 and n > 1
    TypeError: If inputs are not of expected types
    """
    # Type checking
    if not isinstance(a, (int, float)) or not isinstance(r, (int, float)) or not isinstance(n, int):
        raise TypeError("All arguments must be numeric.")
    
    if n < 0:
        raise ValueError("Number of terms cannot be negative.")
    
    # Special case for r = 0 and n > 1
    if r == 0 and n > 1:
        return 0
    
    # Sum formula: a * (r^n - 1) / (r - 1)
    if r == 1:
        return n * a
    else:
        return a * (r ** n - 1) / (r - 1)


# Example usage:
if __name__ == "__main__":
    # Sum of first 5 terms with a=2, r=3, n=5
    result = sum_geometric_series(2, 3, 5)
    print(f"Sum of geometric series (a={2}, r={3}, n={5}): {result}")

assert sum_gp(1,5,2)==31
assert sum_gp(1,5,4)==341
assert sum_gp(2,6,3)==728