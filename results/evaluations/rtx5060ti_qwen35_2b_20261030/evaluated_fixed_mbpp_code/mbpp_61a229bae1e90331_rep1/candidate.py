def find_focus(parabola):
    """
    Find the focus of a parabola given in string format.
    
    The parabola is defined as: y^2 = 4ax, where a > 0.
    The focus is at (a, 0).
    
    Args:
        parabola (str): String representation of the parabola equation.
                        Expected format: "y^2 = 4ax" or "x^2 = 4ay".
    
    Returns:
        tuple: (focus_x, focus_y) as floats.
    
    Raises:
        ValueError: If the input string does not match a valid parabola form.
    """
    import re
    
    s = parabola.strip()
    
    # Match y^2 = 4ax or x^2 = 4ay
    pattern_y2 = r'^y\^2\s*=\s*(?:4a|4A)\s*x$'
    pattern_x2 = r'^x\^2\s*=\s*(?:4a|4A)\s*y$'
    
    if not re.match(pattern_y2, s):
        if not re.match(pattern_x2, s):
            raise ValueError("Invalid parabola format. Expected 'y^2 = 4ax' or 'x^2 = 4ay'.")
    
    # Extract coefficient (a)
    match_y2 = re.search(r'y\^2\s*=\s*(?:4a|4A)\s*x$', s)
    match_x2 = re.search(r'^x\^2\s*=\s*(?:4a|4A)\s*y$', s)
    
    if not match_y2:
        raise ValueError("Could not parse 'y^2 = 4ax' format.")
    
    a = float(match_y2.group(1))
    
    # Focus is at (a, 0)
    return (a, 0.0)

assert parabola_focus(5,3,2)==(-0.3, 1.6)
assert parabola_focus(9,8,4)==(-0.4444444444444444, 2.25)
assert parabola_focus(2,4,6)==(-1.0, 4.125)