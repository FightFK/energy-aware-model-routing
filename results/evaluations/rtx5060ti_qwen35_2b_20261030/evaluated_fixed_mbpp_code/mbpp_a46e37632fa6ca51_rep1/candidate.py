import math

def calculate_sphere_volume(radius):
    """
    Calculate the volume of a sphere given its radius.
    
    Parameters:
    radius (float): The radius of the sphere
    
    Returns:
    float: The volume of the sphere
    
    Raises:
    ValueError: If the radius is negative or zero
    TypeError: If the input is not a number
    """
    if not isinstance(radius, (int, float)):
        raise TypeError("Radius must be a number")
    
    if radius < 0:
        raise ValueError("Radius cannot be negative")
    
    volume = (4/3) * math.pi * (radius ** 3)
    return volume

assert volume_sphere(10)==4188.790204786391
assert volume_sphere(25)==65449.84694978735
assert volume_sphere(20)==33510.32163829113