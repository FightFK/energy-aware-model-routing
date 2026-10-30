def repeat_tuple(t, n):
    """
    Repeats the given tuple n times and returns a new tuple.
    
    Parameters:
        t (tuple): The input tuple to be repeated.
        n (int): The number of times to repeat the tuple.
        
    Returns:
        tuple: A new tuple containing the original tuple repeated n times.
    """
    return tuple([t] * n)

assert repeat_tuples((1, 3), 4) == ((1, 3), (1, 3), (1, 3), (1, 3))
assert repeat_tuples((1, 2), 3) == ((1, 2), (1, 2), (1, 2))
assert repeat_tuples((3, 4), 5) == ((3, 4), (3, 4), (3, 4), (3, 4), (3, 4))