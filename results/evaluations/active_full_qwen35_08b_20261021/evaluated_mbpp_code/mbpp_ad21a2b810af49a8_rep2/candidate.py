def get_rectangle_area(width, height):
    """
    Calculate the area of a rectangle given its width and height.
    
    Parameters:
        width (int): The width of the rectangle.
        height (int): The height of the rectangle.
    
    Returns:
        int: The area of the rectangle (width * height).
    
    Raises:
        ValueError: If either width or height is not an integer.
    """
    if not isinstance(width, int) or not isinstance(height, int):
        raise ValueError("Both width and height must be integers.")
    return width * height

assert rectangle_area(10,20)==200
assert rectangle_area(10,5)==50
assert rectangle_area(4,2)==8