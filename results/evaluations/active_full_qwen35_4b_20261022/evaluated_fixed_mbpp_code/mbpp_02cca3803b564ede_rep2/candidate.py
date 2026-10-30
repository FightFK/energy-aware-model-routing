def is_isosceles(a, b, c):
    """
    Check if a triangle with sides a, b, and c is isosceles.
    
    A triangle is isosceles if at least two of its sides are equal.
    Also validates that the sides form a valid triangle.
    
    Parameters:
        a (float or int): Length of side a
        b (float or int): Length of side b
        c (float or int): Length of side c
    
    Returns:
        bool: True if the triangle is isosceles, False otherwise
    """
    # Check for valid triangle inequality
    if (a + b <= c) or (a + c <= b) or (b + c <= a):
        return False
    
    # Check if at least two sides are equal
    return (a == b) or (a == c) or (b == c)


# Example usage:
if __name__ == "__main__":
    print(is_isosceles(5, 5, 8))   # True
    print(is_isosceles(3, 4, 5))   # False
    print(is_isosceles(7, 7, 7))   # True (equilateral is also isosceles)

assert check_isosceles(6,8,12)==False 
assert check_isosceles(6,6,12)==True
assert check_isosceles(6,16,20)==False