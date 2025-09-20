def sort(width: float, height: float, length: float, mass: float) -> str:
   
    # Calculate the volume of the package
    volume = width * height * length

    # Determine if the package is bulky
    is_bulky = volume >= 1_000_000 or width >= 150 or height >= 150 or length >= 150

    # Determine if the package is heavy
    is_heavy = mass >= 20

    # Apply the sorting rules based on the package's properties
    if is_bulky and is_heavy:
        return "REJECTED"
    elif is_bulky or is_heavy:
        return "SPECIAL"
    else:
        return "STANDARD"

# --- Test Cases ---
# This section demonstrates the function's correct sorting logic with various inputs.

# 1. Standard Package (not bulky, not heavy)
print("--- Test Case 1: Standard Package ---")
standard_package = sort(100, 10, 10, 5)
print(f"Dimensions: 100x10x10 cm, Mass: 5 kg -> Stack: {standard_package}")
assert standard_package == "STANDARD"
print("Test Passed!\n")

# 2. Heavy Package (not bulky, but heavy)
print("--- Test Case 2: Heavy Package ---")
heavy_package = sort(50, 50, 50, 25)
print(f"Dimensions: 50x50x50 cm, Mass: 25 kg -> Stack: {heavy_package}")
assert heavy_package == "SPECIAL"
print("Test Passed!\n")

# 3. Bulky by Volume (bulky by volume, not heavy)
print("--- Test Case 3: Bulky by Volume Package ---")
bulky_by_volume = sort(110, 100, 100, 10)
print(f"Dimensions: 110x100x100 cm, Mass: 10 kg -> Stack: {bulky_by_volume}")
assert bulky_by_volume == "SPECIAL"
print("Test Passed!\n")

# 4. Bulky by Dimension (bulky by dimension, not heavy)
print("--- Test Case 4: Bulky by Dimension Package ---")
bulky_by_dimension = sort(20, 20, 160, 10)
print(f"Dimensions: 20x20x160 cm, Mass: 10 kg -> Stack: {bulky_by_dimension}")
assert bulky_by_dimension == "SPECIAL"
print("Test Passed!\n")

# 5. Rejected Package (bulky AND heavy)
print("--- Test Case 5: Rejected Package ---")
rejected_package = sort(150, 150, 150, 30)
print(f"Dimensions: 150x150x150 cm, Mass: 30 kg -> Stack: {rejected_package}")
assert rejected_package == "REJECTED"
print("Test Passed!\n")

# 6. Edge Case: Exactly the limits for bulky and heavy
print("--- Test Case 6: Edge Case (Bulky & Heavy) ---")
edge_case_rejected = sort(150, 1, 1, 20)
print(f"Dimensions: 150x1x1 cm, Mass: 20 kg -> Stack: {edge_case_rejected}")
assert edge_case_rejected == "REJECTED"
print("Test Passed!\n")
