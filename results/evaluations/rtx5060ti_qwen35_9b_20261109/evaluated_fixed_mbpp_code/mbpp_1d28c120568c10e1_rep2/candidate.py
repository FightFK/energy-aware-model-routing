def max_path_sum(triangle):
    if not triangle:
        return 0
    
    # Start from the second to last row and move upwards
    for i in range(len(triangle) - 2, -1, -1):
        for j in range(len(triangle[i])):
            # Choose the maximum of the two possible paths below
            triangle[i][j] += max(triangle[i + 1][j], triangle[i + 1][j + 1])
    
    return triangle[0][0]

assert max_path_sum([[1, 0, 0], [4, 8, 0], [1, 5, 3]], 2, 2) == 14
assert max_path_sum([[13, 0, 0], [7, 4, 0], [2, 4, 6]], 2, 2) == 24 
assert max_path_sum([[2, 0, 0], [11, 18, 0], [21, 25, 33]], 2, 2) == 53