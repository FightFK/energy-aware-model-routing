def find_parabola_focus(a, h, k):
    """
    Calculates the focus of a parabola given its vertex (h, k) and coefficient 'a'.
    
    The standard form is y = a(x - h)^2 + k for vertical parabolas.
    The focus is located at (h, k + 1/(4a)).
    
    Parameters:
    a (float): Coefficient of the squared term. Must not be zero.
    h (float): x-coordinate of the vertex.
    k (float): y-coordinate of the vertex.
    
    Returns:
    tuple: (x_focus, y_focus)
    
    Raises:
    ValueError: If 'a' is zero.
    """
    if a == 0:
        raise ValueError("Coefficient 'a' cannot be zero for a parabola.")
    
    focus_x = h
    focus_y = k + (1 / (4 * a))
    
    return (focus_x, focus_y)

assert parabola_focus(5,3,2)==(-0.3, 1.6)
assert parabola_focus(9,8,4)==(-0.4444444444444444, 2.25)
assert parabola_focus(2,4,6)==(-1.0, 4.125)