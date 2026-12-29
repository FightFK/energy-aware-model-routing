def is_equilateral_triangle(a, b, c):
    """
    Check if a triangle with sides a, b, and c is equilateral.
    
    An equilateral triangle has all three sides equal.
    Additionally, the triangle inequality must hold for any valid triangle.
    
    Parameters:
        a (float or int): Length of side a
        b (float or int): Length of side b
        c (float or int): Length of side c
    
    Returns:
        bool: True if the triangle is equilateral, False otherwise.
    """
    # Check for valid triangle inequality
    if (a + b <= c) or (a + c <= b) or (b + c <= a):
        return False
    
    # Check if all sides are equal
    return a == b == c

# Example usage:
# print(is_equilateral_triangle(5, 5, 5))   # True
# print(is_equilateral_triangle(3, 4, 5))   # False

assert check_equilateral(6,8,12)==False 
assert check_equilateral(6,6,12)==False
assert check_equilateral(6,6,6)==True