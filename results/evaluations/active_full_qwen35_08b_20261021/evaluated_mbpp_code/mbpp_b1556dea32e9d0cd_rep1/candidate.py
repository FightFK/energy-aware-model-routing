def calculate_cylinder_perimeter(radius, height):
    """
    Calculate the lateral (side) and total perimeters of a cylinder.
    
    Parameters:
        radius (float): Radius of the base circle.
        height (float): Height of the cylinder.
    
    Returns:
        tuple: (lateral_perimeter, total_perimeter)
    """
    # Lateral perimeter = 2 * pi * r
    lateral_perimeter = 2 * math.pi * radius
    
    # Total perimeter = lateral perimeter + circumference of base
    total_perimeter = lateral_perimeter + 2 * math.pi * radius
    
    return (lateral_perimeter, total_perimeter)

# Example usage:
if __name__ == "__main__":
    r = 5.0
    h = 10.0
    perimeter_result = calculate_cylinder_perimeter(r, h)
    print(f"Lateral Perimeter: {perimeter_result[0]}")
    print(f"Total Perimeter: {perimeter_result[1]}")

assert perimeter(2,4) == 12
assert perimeter(1,2) == 6
assert perimeter(3,1) == 8