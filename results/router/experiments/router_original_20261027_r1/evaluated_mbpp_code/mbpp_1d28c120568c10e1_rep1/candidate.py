def max_total_path_sum(triangle):
    """
    Find the maximum total path sum from top to bottom of a triangle.
    
    Args:
        triangle: List of lists representing the triangle
        
    Returns:
        int: Maximum total path sum
    """
    n = len(triangle)
    # dp[i][j] stores the max path sum from top to (i, j)
    dp = [[0] * n for _ in range(n)]
    
    # Base case: first row
    for i in range(n):
        dp[i][i] = triangle[i][i]
    
    # Fill DP table
    for i in range(1, n):
        for j in range(i + 1):
            if j == i:
                dp[i][j] = triangle[i][j] + dp[i - 1][j]
            else:
                dp[i][j] = triangle[i][j] + max(dp[i - 1][j], dp[i - 1][j - 1])
    
    # The answer is the maximum value in the last row
    return max(dp[n - 1])

assert max_path_sum([[1, 0, 0], [4, 8, 0], [1, 5, 3]], 2, 2) == 14
assert max_path_sum([[13, 0, 0], [7, 4, 0], [2, 4, 6]], 2, 2) == 24 
assert max_path_sum([[2, 0, 0], [11, 18, 0], [21, 25, 33]], 2, 2) == 53