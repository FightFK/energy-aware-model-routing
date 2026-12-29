import math

def cylinder_perimeter(radius, height):
    """
    Calculate the perimeter of a cylinder's base (circumference).
    
    Parameters:
    radius (float): Radius of the cylinder's base
    height (float): Height of the cylinder (not used for perimeter calculation)
    
    Returns:
    float: Circumference of the base = 2 * pi * r
    """
    return 2 * math.pi * radius

# Example usage:
if __name__ == "__main__":
    r = 5.0
    h = 10.0
    perimeter = cylinder_perimeter(r, h)
    print(f"Perimeter of the base: {perimeter:.2f}")

assert perimeter(2,4) == 12
assert perimeter(1,2) == 6
assert perimeter(3,1) == 8