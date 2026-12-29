def triangular_prism_volume(base_side, height):
    """
    Calculate the volume of a triangular prism.
    
    Assumes an equilateral triangle base with side length 'base_side'.
    Volume = (Area of Base) * Height
    
    Parameters:
        base_side (float): Length of one side of the equilateral triangle base.
        height (float): Height of the prism (distance between triangular bases).
    
    Returns:
        float: Volume of the triangular prism.
    """
    import math
    
    # Area of an equilateral triangle = (sqrt(3)/4) * side^2
    area_base = (math.sqrt(3) / 4) * (base_side ** 2)
    
    volume = area_base * height
    return volume

assert find_Volume(10,8,6) == 240
assert find_Volume(3,2,2) == 6
assert find_Volume(1,2,1) == 1