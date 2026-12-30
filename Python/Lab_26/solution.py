import numpy as np

print("=" * 40)
print("      IMAGE DATA PROCESSING TOOL")
print("=" * 40)
print()

grid = np.arange(10, 161, 10).reshape(4, 4)

print("--- 1. Original 4x4 Pixel Grid ---")
print(grid)
print("Shape     :", grid.shape)
print("Dimensions:", grid.ndim)

print()
print("--- 2. Pixel Indexing ---")
print("Top-left pixel [0, 0]   :", grid[0, 0])
print("Bottom-right   [-1, -1] :", grid[-1, -1])

row = int(input("Enter row index (0-3) to inspect   : "))
col = int(input("Enter column index (0-3) to inspect: "))
if 0 <= row < 4 and 0 <= col < 4:
    print(f"Pixel at ({row}, {col}) = {grid[row, col]}")
else:
    print("[ERROR] Index out of bounds. Please enter values from 0 to 3.")

print()
print("--- 3. Slicing & Cropping ---")
slice_col = int(input("Enter column index (0-3) to extract full column: "))
if 0 <= slice_col < 4:
    print(f"Column {slice_col} pixels:", grid[:, slice_col])
else:
    print("[ERROR] Column index out of bounds. Please enter a value from 0 to 3.")

crop = grid[:2, :2].copy()
print()
print("Cropped Top-Left 2x2 Region:")
print(crop)

brightness = int(input("Enter brightness value to add to cropped patch (e.g., 25): "))
crop = crop + brightness
print("Brightened Crop:")
print(crop)
print("Original Image Top-Left [0, 0] Still Unchanged:", grid[0, 0])

print()
print("--- 4. Reshaping & Orientation ---")
reshaped = grid.reshape(2, 8)
print("Reshaped (2x8):")
print(reshaped)

transposed = grid.T
print("Transposed (.T):")
print(transposed)

flattened = grid.flatten()
print("Flattened Back to 1D:", flattened)
print("Flattened Shape     :", flattened.shape)
