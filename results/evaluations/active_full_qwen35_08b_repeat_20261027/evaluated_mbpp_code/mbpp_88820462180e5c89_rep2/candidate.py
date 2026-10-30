def square_sum(n):
    """Calculate the difference between the sum of squares of the first n natural numbers."""
    return (n * (n + 1) // 2) ** 2 - (n * (n + 1) // 2)

assert sum_difference(12)==5434
assert sum_difference(20)==41230
assert sum_difference(54)==2151270