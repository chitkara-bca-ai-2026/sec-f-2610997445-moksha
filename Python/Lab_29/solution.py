import os
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILENAME = os.path.join(BASE_DIR, "sales_data.csv")

print("=" * 40)
print("          SALES DATA ANALYSIS")
print("=" * 40)
print()

if not os.path.exists(FILENAME):
    print("[ERROR] File 'sales_data.csv' not found.")
else:
    df = pd.read_csv(FILENAME)

    print("--- 1. All Sales Transactions ---")
    print(df.to_string(index=False))

    print()
    print("Dataset Shape:", df.shape)
    print("First 5 Rows :")
    print(df.head().to_string(index=False))

    print()
    min_amt = float(input("Enter minimum amount to filter: "))
    filtered_amt = df[df["Amount"] >= min_amt]

    print()
    print(f"--- 2. Transactions with Amount >= {min_amt:.2f} ---")
    if len(filtered_amt) > 0:
        print(filtered_amt.to_string(index=False))
    else:
        print("No matching transactions found.")
    print("Total Matching Records:", len(filtered_amt))

    print()
    city = input("Enter City name to filter: ").strip()
    filtered_both = df[(df["City"] == city) & (df["Amount"] >= min_amt)]

    print()
    print(f"--- 3. Transactions in '{city}' with Amount >= {min_amt:.2f} ---")
    if len(filtered_both) > 0:
        print(filtered_both.to_string(index=False))
    else:
        print("No matching transactions found.")
    print("Total Matching Records:", len(filtered_both))
