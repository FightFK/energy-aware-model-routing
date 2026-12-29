from math import pi

def cylinder_perimeter(radius, height):
    """
    Calculate the lateral surface area and circumference of a cylinder.
    
    Parameters:
    radius (float): Radius of the base circle
    height (float): Height of the cylinder
    
    Returns:
    float: Perimeter of the cylinder (lateral surface)
    
    Raises:
    ValueError: If radius or height is negative
    """
    if radius < 0 or height < 0:
        raise ValueError("Radius and height must be non-negative.")
    
    circumference = 2 * pi * radius
    lateral_area = circumference * height
    
    return lateral_area

assert perimeter(2,4) == 12
assert perimeter(1,2) == 6
assert perimeter(3,1) == 8