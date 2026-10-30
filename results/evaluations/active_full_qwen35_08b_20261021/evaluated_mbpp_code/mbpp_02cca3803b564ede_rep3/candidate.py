def is_isosceles(a, b, c):
    """Check if a triangle is isosceles (at least two sides are equal)."""
    return a == b or b == c or a == c

# Example usage:
if __name__ == "__main__":
    # Test cases
    print(is_isosceles(3, 4, 5))  # True
    print(is_isosceles(3, 3, 4))  # True
    print(is_isosceles(3, 4, 6))  # False
    print(is_isosceles(10, 10, 20))  # True
    print(is_isosceles(5, 5, 7))  # False

assert check_isosceles(6,8,12)==False 
assert check_isosceles(6,6,12)==True
assert check_isosceles(6,16,20)==False