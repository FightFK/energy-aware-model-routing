def min_of_three(a, b, c):
    """
    Returns the minimum of three numbers.
    
    Parameters:
        a (int or float): First number
        b (int or float): Second number
        c (int or float): Third number
        
    Returns:
        int or float: The smallest of the three numbers
    """
    return min(a, b, c)

assert min_of_three(10,20,0)==0
assert min_of_three(19,15,18)==15
assert min_of_three(-10,-20,-30)==-30