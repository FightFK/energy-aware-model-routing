def find_parabola_focus(a, h=0, k=0):
    """
    Calculates the focus of a parabola given in standard form: y = a(x - h)^2 + k.
    
    Parameters:
        a (float): Coefficient of the squared term (must be non-zero).
        h (float): x-coordinate of the vertex.
        k (float): y-coordinate of the vertex.
        
    Returns:
        tuple: (focus_x, focus_y) coordinates of the parabola's focus.
        
    Raises:
        ValueError: If 'a' is zero.
    """
    if a == 0:
        raise ValueError("Coefficient 'a' cannot be zero for a parabola.")
    
    # The distance from vertex to focus is p = 1 / (4a)
    p = 1 / (4 * a)
    
    # Focus coordinates are (h, k + p)
    focus_x = h
    focus_y = k + p
    
    return focus_x, focus_y

# Example usage:
# focus = find_parabola_focus(2, h=3, k=5)
# print(focus)  # Output: (3.0, 6.125)

assert parabola_focus(5,3,2)==(-0.3, 1.6)
assert parabola_focus(9,8,4)==(-0.4444444444444444, 2.25)
assert parabola_focus(2,4,6)==(-1.0, 4.125)