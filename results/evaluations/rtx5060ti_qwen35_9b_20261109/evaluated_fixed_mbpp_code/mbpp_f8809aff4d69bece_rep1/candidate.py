def count_inversions(tuple_list):
    """
    Counts the total number of inversions across all tuples in the given list.
    An inversion is a pair of indices (i, j) such that i < j and tuple[i] > tuple[j].
    
    Args:
        tuple_list (list of tuple): List containing tuples of comparable elements.
        
    Returns:
        int: Total number of inversions found across all tuples.
    """
    total_inversions = 0
    
    for t in tuple_list:
        n = len(t)
        # Iterate through each pair of indices (i, j) where i < j
        for i in range(n):
            for j in range(i + 1, n):
                if t[i] > t[j]:
                    total_inversions += 1
                    
    return total_inversions

# Example usage:
if __name__ == "__main__":
    data = [(3, 1, 2), (5, 4, 6), (10, 9)]
    print(count_inversions(data))  # Output: 4

assert inversion_elements((7, 8, 9, 1, 10, 7)) == (-8, -9, -10, -2, -11, -8)
assert inversion_elements((2, 4, 5, 6, 1, 7)) == (-3, -5, -6, -7, -2, -8)
assert inversion_elements((8, 9, 11, 14, 12, 13)) == (-9, -10, -12, -15, -13, -14)