from math import pi

def cone_volume():
    """
    Calculate the volume of a cone given its radius and height.
    
    Parameters:
        r (float): Radius of the cone
        h (float): Height of the cone
    
    Returns:
        float: Volume of the cone
    """
    return (1/3) * pi * r ** 2 * h

# Example usage
if __name__ == "__main__":
    # Test with sample values
    r = 5.0
    h = 10.0
    
    volume = cone_volume(r, h)
    print(f"Volume of cone: {volume}")

assert volume_cone(5,12)==314.15926535897927
assert volume_cone(10,15)==1570.7963267948965
assert volume_cone(19,17)==6426.651371693521