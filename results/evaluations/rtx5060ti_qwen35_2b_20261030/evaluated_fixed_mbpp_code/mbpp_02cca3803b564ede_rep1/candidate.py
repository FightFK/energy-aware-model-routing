def is_isosceles(a, b, c):
    sides = sorted([a, b, c])
    return sides[0] == sides[1]

# Example usage:
print(is_isosceles(3, 4, 5))  # False (scalene)
print(is_isosceles(3, 3, 4))  # True (isosceles)
print(is_isosceles(5, 5, 5))  # True (equilateral is also isosceles)

assert check_isosceles(6,8,12)==False 
assert check_isosceles(6,6,12)==True
assert check_isosceles(6,16,20)==False