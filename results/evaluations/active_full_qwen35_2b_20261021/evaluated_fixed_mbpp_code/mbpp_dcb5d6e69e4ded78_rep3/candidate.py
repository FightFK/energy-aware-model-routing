import math

def surface_area_of_cone(radius, height):
    """
    Calculate the total surface area of a right circular cone.
    
    Parameters:
    radius (float): Radius of the base of the cone
    height (float): Height of the cone
    
    Returns:
    float: Total surface area of the cone
    
    Note: This function assumes the input values are non-negative.
    """
    if radius < 0 or height < 0:
        raise ValueError("Radius and height must be non-negative.")
    
    base_area = math.pi * radius ** 2
    slant_height = math.sqrt(radius**2 + height**2)
    lateral_area = math.pi * radius * slant_height
    
    total_surface_area = base_area + lateral_area
    return total_surface_area

assert surfacearea_cone(5,12)==282.7433388230814
assert surfacearea_cone(10,15)==880.5179353159282
assert surfacearea_cone(19,17)==2655.923961165254