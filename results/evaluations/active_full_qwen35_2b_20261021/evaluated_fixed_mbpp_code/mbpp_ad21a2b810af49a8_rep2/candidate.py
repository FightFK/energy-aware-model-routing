def calculate_rectangle_area(length, width):
    """
    Calculate the area of a rectangle given its length and width.

    Parameters:
        length (float or int): The length of the rectangle.
        width (float or int): The width of the rectangle.

    Returns:
        float: The area of the rectangle.
    """
    return length * width

assert rectangle_area(10,20)==200
assert rectangle_area(10,5)==50
assert rectangle_area(4,2)==8