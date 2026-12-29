import math

def cone_volume(radius, height):
    """
    Calculate the volume of a cone.
    
    Parameters:
    radius (float): The radius of the base of the cone.
    height (float): The height of the cone.
    
    Returns:
    float: The volume of the cone.
    """
    if radius < 0 or height < 0:
        raise ValueError("Radius and height must be non-negative.")
    
    return (1/3) * math.pi * (radius ** 2) * height

assert volume_cone(5,12)==314.15926535897927
assert volume_cone(10,15)==1570.7963267948965
assert volume_cone(19,17)==6426.651371693521