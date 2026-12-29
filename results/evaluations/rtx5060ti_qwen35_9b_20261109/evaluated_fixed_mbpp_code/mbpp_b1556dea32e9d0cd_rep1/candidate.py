def cylinder_perimeter(radius, height):
    """
    Calculates the total surface area (often referred to as perimeter in some contexts) 
    of a cylinder given its radius and height.
    
    Formula: 2 * pi * r * (r + h)
    
    Parameters:
    radius (float): The radius of the cylinder's base.
    height (float): The height of the cylinder.
    
    Returns:
    float: The total surface area of the cylinder.
    """
    import math
    return 2 * math.pi * radius * (radius + height)

assert perimeter(2,4) == 12
assert perimeter(1,2) == 6
assert perimeter(3,1) == 8