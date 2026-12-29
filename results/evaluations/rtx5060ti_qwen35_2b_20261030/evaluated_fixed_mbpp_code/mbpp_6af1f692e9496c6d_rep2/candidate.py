def replace_last_element(lst, replacement):
    """Replace the last element of the list with another list."""
    if len(lst) == 0:
        return lst + [replacement]
    elif len(lst) == 1:
        return [lst[0]] + [replacement]
    else:
        return lst[:-1] + [replacement]

assert replace_list([1, 3, 5, 7, 9, 10],[2, 4, 6, 8])==[1, 3, 5, 7, 9, 2, 4, 6, 8]
assert replace_list([1,2,3,4,5],[5,6,7,8])==[1,2,3,4,5,6,7,8]
assert replace_list(["red","blue","green"],["yellow"])==["red","blue","yellow"]