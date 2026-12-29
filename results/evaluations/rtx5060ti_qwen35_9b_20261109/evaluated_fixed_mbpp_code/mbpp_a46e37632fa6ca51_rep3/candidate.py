import math

def sphere_volume(radius):
    """
    Calculate the volume of a sphere given its radius.
    
    Parameters:
    radius (float): The radius of the sphere
    
    Returns:
    float: The volume of the sphere
    """
    if radius < 0:
        raise ValueError("Radius cannot be negative")
    
    return (4/3) * math.pi * (radius ** 3)

# Example usage:
# print(sphere_volume(5))

assert volume_sphere(10)==4188.790204786391
assert volume_sphere(25)==65449.84694978735
assert volume_sphere(20)==33510.32163829113