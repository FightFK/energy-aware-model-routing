from typing import Callable, List, Tuple

def calculate_volume(prism_base_area: float, prism_height: float) -> float:
    """
    Calculate the volume of a triangular prism.
    
    Parameters:
    prism_base_area (float): The area of the triangular base.
    prism_height (float): The height of the prism.
    
    Returns:
    float: The volume of the prism.
    
    Raises:
    ValueError: If either parameter is not a number.
    """
    if not isinstance(prism_base_area, (int, float)):
        raise ValueError("prism_base_area must be a number")
    if not isinstance(prism_height, (int, float)):
        raise ValueError("prism_height must be a number")
    
    return prism_base_area * prism_height

assert find_Volume(10,8,6) == 240
assert find_Volume(3,2,2) == 6
assert find_Volume(1,2,1) == 1