def triangular_prism_volume(base_area, height):
    """
    Calculate the volume of a triangular prism.
    
    Parameters:
    base_area (float): The area of the triangular base.
    height (float): The height (length) of the prism.
    
    Returns:
    float: The volume of the triangular prism.
    """
    if base_area < 0 or height < 0:
        raise ValueError("Base area and height must be non-negative.")
    
    return base_area * height

assert find_Volume(10,8,6) == 240
assert find_Volume(3,2,2) == 6
assert find_Volume(1,2,1) == 1