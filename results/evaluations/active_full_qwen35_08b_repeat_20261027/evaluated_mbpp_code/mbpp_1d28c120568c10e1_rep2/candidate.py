def max_path_sum(triangle):
    """
    Find the maximum total path sum in a 2D triangle.
    
    Args:
        triangle (list of list of int): A 2D list representing the triangle.
        
    Returns:
        int: The maximum total path sum.
    """
    if not triangle or not triangle[0]:
        return 0
    
    n = len(triangle)
    m = len(triangle[0])
    
    # Initialize max_sum and current_max with the first element of each row
    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, triangle[i][0])
    
    # Iterate from the second row to find the maximum path sum
    for i in range(1, n):
        current_max = triangle[i][0]
        for j in range(i + 1, m):
            current_max += triangle[i][j]
            if current_max > max_sum:
                max_sum = current_max
    
    return max_sum

assert max_path_sum([[1, 0, 0], [4, 8, 0], [1, 5, 3]], 2, 2) == 14
assert max_path_sum([[13, 0, 0], [7, 4, 0], [2, 4, 6]], 2, 2) == 24 
assert max_path_sum([[2, 0, 0], [11, 18, 0], [21, 25, 33]], 2, 2) == 53