import math

def sphere_volume(radius):
    """Calculate the volume of a sphere given its radius."""
    return (4/3) * math.pi * (radius ** 3)

assert volume_sphere(10)==4188.790204786391
assert volume_sphere(25)==65449.84694978735
assert volume_sphere(20)==33510.32163829113