def remove_all_digits(s):
    """Remove all digits from a string and return the result."""
    return ''.join(c for c in s if not c.isdigit())

assert remove(['4words', '3letters', '4digits']) == ['words', 'letters', 'digits']
assert remove(['28Jan','12Jan','11Jan']) == ['Jan','Jan','Jan']
assert remove(['wonder1','wonder2','wonder3']) == ['wonder','wonder','wonder']