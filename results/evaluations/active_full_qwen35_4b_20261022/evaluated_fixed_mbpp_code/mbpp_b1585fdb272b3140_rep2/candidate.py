def sort_counter(counter):
    """
    Sorts a dictionary (counter) by its values in ascending order.
    
    Args:
        counter (dict): A dictionary with string keys and integer/float values.
        
    Returns:
        list: A list of tuples (key, value) sorted by value.
    """
    return sorted(counter.items(), key=lambda item: item[1])

assert sort_counter({'Math':81, 'Physics':83, 'Chemistry':87})==[('Chemistry', 87), ('Physics', 83), ('Math', 81)]
assert sort_counter({'Math':400, 'Physics':300, 'Chemistry':250})==[('Math', 400), ('Physics', 300), ('Chemistry', 250)]
assert sort_counter({'Math':900, 'Physics':1000, 'Chemistry':1250})==[('Chemistry', 1250), ('Physics', 1000), ('Math', 900)]