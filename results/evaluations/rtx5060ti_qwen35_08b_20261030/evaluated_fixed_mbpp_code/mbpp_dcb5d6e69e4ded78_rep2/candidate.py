import math

def cone_surface_area(r, h):
    """
    Calculate the surface area of a cone.
    
    Parameters:
    r (float): Radius of the base
    h (float): Height of the cone
    
    Returns:
    float: Surface area of the cone
    """
    # Base area = pi * r^2
    base_area = math.pi * r ** 2
    
    # Slant height s = sqrt(r^2 + h^2)
    slant_height = math.sqrt(r ** 2 + h ** 2)
    
    # Surface Area = Base Area + (1/2) * Perimeter * Slant Height
    surface_area = base_area + (math.pi * r) * slant_height
    
    return surface_area

assert surfacearea_cone(5,12)==282.7433388230814
assert surfacearea_cone(10,15)==880.5179353159282
assert surfacearea_cone(19,17)==2655.923961165254