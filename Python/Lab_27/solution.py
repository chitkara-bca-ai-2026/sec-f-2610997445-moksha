import numpy as np

print("=" * 40)
print("       DATA ANALYSIS & VARIATION TOOL")
print("=" * 40)
print()

n = int(input("How many values do you want to analyze? "))
if n <= 0:
    print("[ERROR] Number of values must be greater than 0.")
else:
    values = []
    for i in range(n):
        val = float(input("Enter value " + str(i + 1) + ": "))
        values.append(val)

    data = np.array(values)
    total = np.sum(data)
    mean_val = np.mean(data)
    min_val = np.min(data)
    max_val = np.max(data)
    var_val = np.var(data)
    std_val = np.std(data)

    print()
    print("--- Dataset Summary ---")
    print("Values Entered :", data)
    print("Total Count    :", len(data))
    print(f"Sum            : {total:.2f}")
    print(f"Mean (Average) : {mean_val:.2f}")
    print(f"Minimum        : {min_val:.2f}")
    print(f"Maximum        : {max_val:.2f}")

    print()
    print("--- Spread & Variation Measures ---")
    print(f"Variance (var)     : {var_val:.2f}")
    print(f"Std Deviation (std): {std_val:.2f}")
    if std_val < 10:
        print("Spread Insight     : Low variation (values stay close to the mean).")
    else:
        print("Spread Insight     : High variation (values are widely spread out).")

    above_mean = data[data > mean_val]
    print()
    print("--- Values Above Mean ---")
    print("Above-Mean Values :", above_mean)
    print("Count Above Mean  :", len(above_mean))
