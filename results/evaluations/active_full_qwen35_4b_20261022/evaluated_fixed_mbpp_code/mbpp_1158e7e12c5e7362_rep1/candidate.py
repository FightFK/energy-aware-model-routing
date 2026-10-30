def find_common_divisor(a, b):
    """
    Finds the greatest common divisor (GCD) of two numbers.
    
    Parameters:
        a (int): First number
        b (int): Second number
    
    Returns:
        int: The greatest common divisor of a and b
    """
    return abs(a) if a == 0 else find_common_divisor(b, a % b)

# Example usage:
# result = find_common_divisor(48, 18)
# print(result)  # Output: 6

assert num_comm_div(2,4) == 2
assert num_comm_div(2,8) == 2
assert num_comm_div(12,24) == 6