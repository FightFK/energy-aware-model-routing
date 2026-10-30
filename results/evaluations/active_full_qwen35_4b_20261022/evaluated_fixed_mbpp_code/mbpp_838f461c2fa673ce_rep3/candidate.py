def nth_carol_number(n):
    """
    Computes the n'th Carol number based on the recurrence relation:
    C(0) = 1, C(1) = 1, and C(n) = C(n-1) + C(n-2) for n >= 2.
    This is essentially the Fibonacci sequence starting with 1, 1.

    Parameters:
        n (int): The index of the Carol number to find (0-indexed).

    Returns:
        int: The n'th Carol number.
    """
    if n < 0:
        raise ValueError("n must be a non-negative integer")
    
    if n == 0 or n == 1:
        return 1
    
    a, b = 1, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b

assert get_carol(2) == 7
assert get_carol(4) == 223
assert get_carol(5) == 959