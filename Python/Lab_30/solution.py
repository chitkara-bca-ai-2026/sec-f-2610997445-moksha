import os
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILENAME = os.path.join(BASE_DIR, "campus_sales.csv")

print("=" * 40)
print("       STATISTICAL DATA ANALYSIS")
print("=" * 40)
print()

if not os.path.exists(FILENAME):
    print("[ERROR] File 'campus_sales.csv' not found.")
else:
    df = pd.read_csv(FILENAME)

    print("--- Dataset ---")
    print(df.to_string(index=False))

    print()
    print("--- Numerical Column Statistics ---")
    for col in ["Units_Sold", "Revenue"]:
        print(f"{col} -> Mean: {df[col].mean():.2f} | Max: {df[col].max()} | Min: {df[col].min()}")

    print()
    selected = input("Select column (Units_Sold / Revenue): ").strip()
    if selected not in ["Units_Sold", "Revenue"]:
        print("[ERROR] Invalid column name. Please enter Units_Sold or Revenue.")
    else:
        print()
        print(f"--- Summary for '{selected}' ---")
        print(f"Mean Value   : {df[selected].mean():.2f}")
        print(f"Maximum Value: {df[selected].max()}")
        print(f"Minimum Value: {df[selected].min()}")

        highest_record = df.loc[df[selected].idxmax()]
        lowest_record = df.loc[df[selected].idxmin()]

        print()
        print("--- Record with Highest Value ---")
        print(highest_record.to_string())

        print()
        print("--- Record with Lowest Value ---")
        print(lowest_record.to_string())
