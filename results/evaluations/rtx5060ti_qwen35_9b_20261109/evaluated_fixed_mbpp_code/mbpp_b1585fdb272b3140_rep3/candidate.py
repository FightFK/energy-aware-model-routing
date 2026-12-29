from collections import Counter

def sort_counter_by_value(counter):
    """
    Sorts a Counter object by its values in descending order.
    
    Args:
        counter (Counter): A Counter object or any dictionary-like object with integer keys and values.
        
    Returns:
        list: A list of tuples (key, value) sorted by value in descending order.
    """
    return sorted(counter.items(), key=lambda item: item[1], reverse=True)

# Example usage:
if __name__ == "__main__":
    c = Counter(['apple', 'banana', 'apple', 'orange', 'banana', 'banana'])
    print(sort_counter_by_value(c))

assert sort_counter({'Math':81, 'Physics':83, 'Chemistry':87})==[('Chemistry', 87), ('Physics', 83), ('Math', 81)]
assert sort_counter({'Math':400, 'Physics':300, 'Chemistry':250})==[('Math', 400), ('Physics', 300), ('Chemistry', 250)]
assert sort_counter({'Math':900, 'Physics':1000, 'Chemistry':1250})==[('Chemistry', 1250), ('Physics', 1000), ('Math', 900)]