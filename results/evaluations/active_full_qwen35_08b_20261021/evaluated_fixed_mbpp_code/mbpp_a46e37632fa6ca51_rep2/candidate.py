from math import pi

def sphere_volume(radius):
    """
    Calculate the volume of a sphere given its radius.
    
    Parameters:
    radius (float): The radius of the sphere.
    
    Returns:
    float: The volume of the sphere.
    """
    return (4 * pi / 3) * (radius ** 3)

# Example usage:
if __name__ == "__main__":
    r = 5
    print(f"The volume of a sphere with radius {r} is: {sphere_volume(r)}")

assert volume_sphere(10)==4188.790204786391
assert volume_sphere(25)==65449.84694978735
assert volume_sphere(20)==33510.32163829113