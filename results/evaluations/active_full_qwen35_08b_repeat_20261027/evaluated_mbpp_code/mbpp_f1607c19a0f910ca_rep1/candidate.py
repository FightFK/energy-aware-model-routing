from typing import Tuple, List

def sort_by_float(tup: Tuple[float, ...]) -> Tuple[float, ...]:
    """Sort a tuple of floats in ascending order."""
    return tuple(sorted(tup))

# Example usage:
if __name__ == "__main__":
    data = (1.5, 2.0, 3.5, 4.0)
    sorted_data = sort_by_float(data)
    print(sorted_data)

assert float_sort([('item1', '12.20'), ('item2', '15.10'), ('item3', '24.5')])==[('item3', '24.5'), ('item2', '15.10'), ('item1', '12.20')] 
assert float_sort([('item1', '15'), ('item2', '10'), ('item3', '20')])==[('item3', '20'), ('item1', '15'), ('item2', '10')] 
assert float_sort([('item1', '5'), ('item2', '10'), ('item3', '14')])==[('item3', '14'), ('item2', '10'), ('item1', '5')] 