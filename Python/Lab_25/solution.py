import numpy as np

print("=" * 40)
print("    SCIENTIFIC DATA PROCESSING TOOL")
print("=" * 40)
print()

n = int(input("How many readings do you want to enter? "))
if n <= 0:
    print("[ERROR] Number of readings must be greater than 0.")
else:
    values = []
    for i in range(n):
        val = float(input("Enter reading " + str(i + 1) + ": "))
        values.append(val)

    readings = np.array(values)
    baseline = np.zeros(n)

    print()
    print("--- Array Details ---")
    print("Original Readings :", readings)
    print("Dimensions (ndim) :", readings.ndim)
    print("Shape             :", readings.shape)
    print("Total Items (size):", readings.size)
    print("Data Type (dtype) :", readings.dtype)
    print("Baseline (Zeros)  :", baseline)

    print()
    print("--- Adjust Readings ---")
    offset = float(input("Enter adjustment value to add (e.g., 2.5): "))
    factor = float(input("Enter multiplier value to scale (e.g., 1.5): "))

    added_readings = readings + offset
    scaled_readings = readings * factor

    print()
    print("--- Adjusted Arrays ---")
    print(f"After adding {offset}       :", added_readings)
    print(f"After multiplying by {factor}:", scaled_readings)
