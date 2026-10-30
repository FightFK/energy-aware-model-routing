import math

def calculate_cone_volume(radius, height):
    """
    Calculate the volume of a cone given its radius and height.

    Parameters:
        radius (float): The radius of the base of the cone.
        height (float): The height of the cone.

    Returns:
        float: The volume of the cone.
    """
    return (1/3) * math.pi * radius**2 * height

# Example usage:
if __name__ == "__main__":
    r = 5
    h = 10
    volume = calculate_cone_volume(r, h)
    print(f"The volume of the cone is: {volume:.2f}")

assert volume_cone(5,12)==314.15926535897927
assert volume_cone(10,15)==1570.7963267948965
assert volume_cone(19,17)==6426.651371693521