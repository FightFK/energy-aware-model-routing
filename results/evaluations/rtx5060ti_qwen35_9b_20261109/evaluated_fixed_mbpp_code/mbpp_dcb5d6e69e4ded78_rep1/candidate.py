import math

def cone_surface_area(radius, height):
    """
    Calculate the total surface area of a cone.
    
    Parameters:
    radius (float): The radius of the base of the cone.
    height (float): The height of the cone.
    
    Returns:
    float: The total surface area of the cone.
    
    Raises:
    ValueError: If radius or height is negative.
    """
    if radius < 0 or height < 0:
        raise ValueError("Radius and height must be non-negative.")
    
    # Calculate slant height (l) using Pythagorean theorem: l = sqrt(r^2 + h^2)
    slant_height = math.sqrt(radius ** 2 + height ** 2)
    
    # Base area = π * r^2
    base_area = math.pi * radius ** 2
    
    # Lateral surface area = π * r * l
    lateral_surface_area = math.pi * radius * slant_height
    
    # Total surface area = Base area + Lateral surface area
    total_surface_area = base_area + lateral_surface_area
    
    return total_surface_area

assert surfacearea_cone(5,12)==282.7433388230814
assert surfacearea_cone(10,15)==880.5179353159282
assert surfacearea_cone(19,17)==2655.923961165254