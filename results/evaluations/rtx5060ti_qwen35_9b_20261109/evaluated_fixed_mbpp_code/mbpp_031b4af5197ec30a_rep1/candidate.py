def is_equilateral(a, b, c):
    """
    Prints whether the triangle with sides a, b, and c is equilateral.
    
    An equilateral triangle has all three sides of equal length.
    Also checks for valid triangle inequality if needed, but strictly 
    for "equilateral" check, we just compare sides.
    """
    if a == b == c:
        print("The triangle is equilateral.")
    else:
        print("The triangle is not equilateral.")

# Example usage (uncomment to test):
# is_equilateral(5, 5, 5)
# is_equilateral(3, 4, 5)

assert check_equilateral(6,8,12)==False 
assert check_equilateral(6,6,12)==False
assert check_equilateral(6,6,6)==True