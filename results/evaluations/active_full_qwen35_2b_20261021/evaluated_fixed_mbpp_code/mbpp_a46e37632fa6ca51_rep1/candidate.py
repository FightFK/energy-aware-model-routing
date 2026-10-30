import math

def volume_of_sphere(radius):
    """Calculate the volume of a sphere given its radius."""
    return (4/3) * math.pi * (radius ** 3)

# Example usage:
if __name__ == "__main__":
    r = float(input("Enter the radius of the sphere: "))
    vol = volume_of_sphere(r)
    print(f"The volume of the sphere is {vol:.2f}")

assert volume_sphere(10)==4188.790204786391
assert volume_sphere(25)==65449.84694978735
assert volume_sphere(20)==33510.32163829113