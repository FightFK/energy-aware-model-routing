def is_equilateral(a, b, c):
    """Check if three sides form an equilateral triangle."""
    return a == b and b == c and a == c

# Example usage:
if __name__ == "__main__":
    # Test cases
    print(is_equilateral(3, 4, 5))  # False
    print(is_equilateral(3, 3, 3))  # True
    print(is_equilateral(10, 20, 20)) # False

assert check_equilateral(6,8,12)==False 
assert check_equilateral(6,6,12)==False
assert check_equilateral(6,6,6)==True