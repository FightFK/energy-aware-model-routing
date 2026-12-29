def is_isosceles(a, b, c):
    """
    Prints whether a triangle with sides a, b, and c is isosceles or not.
    
    An isosceles triangle has at least two sides of equal length.
    Also validates that the sides can form a valid triangle.
    """
    # Validate input: sides must be positive numbers
    if a <= 0 or b <= 0 or c <= 0:
        print("Invalid triangle: all sides must be positive.")
        return

    # Validate triangle inequality theorem
    if (a + b <= c) or (a + c <= b) or (b + c <= a):
        print("Invalid triangle: the sum of any two sides must be greater than the third side.")
        return

    # Check for isosceles condition
    if a == b or b == c or a == c:
        print(f"The triangle with sides {a}, {b}, and {c} is isosceles.")
    else:
        print(f"The triangle with sides {a}, {b}, and {c} is not isosceles.")

# Example usage (uncomment to run):
# is_isosceles(5, 5, 8)

assert check_isosceles(6,8,12)==False 
assert check_isosceles(6,6,12)==True
assert check_isosceles(6,16,20)==False