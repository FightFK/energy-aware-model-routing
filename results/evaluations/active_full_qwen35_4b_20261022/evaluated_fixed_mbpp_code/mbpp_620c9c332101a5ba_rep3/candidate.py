def find_parabola_vertex(a, b, c):
    """
    Finds the vertex (h, k) of a parabola defined by y = ax^2 + bx + c.
    
    Parameters:
        a (float): Coefficient of x^2
        b (float): Coefficient of x
        c (float): Constant term
    
    Returns:
        tuple: (h, k) where h is the x-coordinate and k is the y-coordinate of the vertex.
               Raises ValueError if a is 0 (not a parabola).
    """
    if a == 0:
        raise ValueError("Coefficient 'a' cannot be zero for a parabola.")
    
    h = -b / (2 * a)
    k = a * h**2 + b * h + c
    
    return (h, k)

assert parabola_vertex(5,3,2)==(-0.3, 1.55)
assert parabola_vertex(9,8,4)==(-0.4444444444444444, 2.2222222222222223)
assert parabola_vertex(2,4,6)==(-1.0, 4.0)