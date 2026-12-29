def volume_triangular_prism(base_length, base_width, height):
    """
    Calculate the volume of a triangular prism.

    Parameters:
        base_length (float): Length of one side of the triangular base.
        base_width (float): Width of the other side of the triangular base.
        height (float): Height of the prism perpendicular to the base.

    Returns:
        float: Volume of the triangular prism.
    """
    area_base = 0.5 * base_length * base_width
    return area_base * height

assert find_Volume(10,8,6) == 240
assert find_Volume(3,2,2) == 6
assert find_Volume(1,2,1) == 1