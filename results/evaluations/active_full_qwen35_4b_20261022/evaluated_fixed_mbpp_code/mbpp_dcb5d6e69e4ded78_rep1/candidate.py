import math

def cone_surface_area(radius, height):
    """
    Calculate the total surface area of a cone.
    
    Parameters:
        radius (float): The radius of the base of the cone.
        height (float): The vertical height of the cone.
        
    Returns:
        float: The total surface area of the cone.
    """
    slant_height = math.sqrt(radius**2 + height**2)
    base_area = math.pi * radius**2
    lateral_area = math.pi * radius * slant_height
    return base_area + lateral_area

assert surfacearea_cone(5,12)==282.7433388230814
assert surfacearea_cone(10,15)==880.5179353159282
assert surfacearea_cone(19,17)==2655.923961165254