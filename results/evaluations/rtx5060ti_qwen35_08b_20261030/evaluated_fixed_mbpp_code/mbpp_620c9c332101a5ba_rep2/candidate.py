def find_vertex(x, y):
    """
    Find the vertex of a parabola defined by x = ax^2 + bx + c and y = f(x).
    
    Parameters:
        x (float): The x-coordinate of the vertex.
        y (float): The y-coordinate of the vertex.
    
    Returns:
        tuple: A tuple containing (x, y) where x is the x-coordinate and y is the y-coordinate of the vertex.
    
    Raises:
        ValueError: If x or y are not numbers.
    """
    if not isinstance(x, (int, float)) or not isinstance(y, (int, float)):
        raise ValueError("x and y must be numeric values.")
    
    # Calculate the vertex coordinates
    x_vertex = -b / (2 * a)
    y_vertex = f(x_vertex)
    
    return (x_vertex, y_vertex)

assert parabola_vertex(5,3,2)==(-0.3, 1.55)
assert parabola_vertex(9,8,4)==(-0.4444444444444444, 2.2222222222222223)
assert parabola_vertex(2,4,6)==(-1.0, 4.0)