def cone_volume(radius, height):
    """
    Calculate the volume of a cone given its radius and height.
    
    Formula: V = (1/3) * pi * r^2 * h
    
    Parameters:
    radius (float): The radius of the base of the cone
    height (float): The height of the cone
    
    Returns:
    float: The volume of the cone
    """
    import math
    return (1/3) * math.pi * (radius ** 2) * height

assert volume_cone(5,12)==314.15926535897927
assert volume_cone(10,15)==1570.7963267948965
assert volume_cone(19,17)==6426.651371693521