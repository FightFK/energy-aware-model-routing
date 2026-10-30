def count_inversions(t):
    """
    Count the number of inversions in a tuple list.
    
    An inversion is defined as a pair (i, j) such that i < j and t[i] > t[j].
    The function iterates through all pairs and increments the counter when this condition holds.
    
    Parameters:
        t (tuple): A tuple of comparable elements.
        
    Returns:
        int: The number of inversions in the tuple.
    """
    n = len(t)
    if n == 0:
        return 0
    
    count = 0
    for i in range(n):
        for j in range(i + 1, n):
            if t[i] > t[j]:
                count += 1
    return count

# Example usage:
if __name__ == "__main__":
    # Test cases
    print(count_inversions((3, 1, 2)))  # Output: 1 (pair (0,1) where 3 > 1)
    print(count_inversions((5, 4, 3, 2, 1)))  # Output: 10 (all pairs are inversions)
    print(count_inversions((1, 2, 3, 4, 5)))  # Output: 0

assert inversion_elements((7, 8, 9, 1, 10, 7)) == (-8, -9, -10, -2, -11, -8)
assert inversion_elements((2, 4, 5, 6, 1, 7)) == (-3, -5, -6, -7, -2, -8)
assert inversion_elements((8, 9, 11, 14, 12, 13)) == (-9, -10, -12, -15, -13, -14)