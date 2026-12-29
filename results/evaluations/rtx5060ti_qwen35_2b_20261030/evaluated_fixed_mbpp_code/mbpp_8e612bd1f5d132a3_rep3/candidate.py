def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def is_coprime(n1, n2):
    if n1 <= 0 or n2 <= 0:
        return False
    common = gcd(n1, n2)
    return common == 1

# Example usage:
print(is_coprime(17, 19))  # True
print(is_coprime(8, 12))   # False

assert is_coprime(17,13) == True
assert is_coprime(15,21) == False
assert is_coprime(25,45) == False