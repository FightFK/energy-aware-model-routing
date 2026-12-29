import math

def find_vertex(a, b, c):
    """
    Find the vertex of a parabola given in the form ax^2 + bx + c.
    
    Parameters:
    a (float): Coefficient of x^2
    b (float): Coefficient of x
    c (float): Constant term
    
    Returns:
    tuple: (x, y) coordinates of the vertex
    """
    if a == 0:
        raise ValueError("The coefficient 'a' must not be zero for a valid parabola.")
    
    h = -b / (2 * a)
    k = c - b * h / a
    
    return h, k

assert parabola_vertex(5,3,2)==(-0.3, 1.55)
assert parabola_vertex(9,8,4)==(-0.4444444444444444, 2.2222222222222223)
assert parabola_vertex(2,4,6)==(-1.0, 4.0)