import pandas as pd

print("=" * 42)
print("    EMPLOYEE RECORD MANAGEMENT SYSTEM")
print("=" * 42)
print()

data = {
    "Emp_ID": [101, 102, 103, 104, 105],
    "Name": ["Aman", "Riya", "Karan", "Neha", "Vikram"],
    "Department": ["IT", "HR", "IT", "Finance", "HR"],
    "Salary": [55000, 48000, 62000, 52000, 46000]
}

df = pd.DataFrame(data)

print("--- 1. Employee Table ---")
print(df.to_string(index=False))

print()
print("--- 2. Basic DataFrame Information ---")
print("Shape (Rows, Columns):", df.shape)
print("Column Names         :", list(df.columns))
print()
print("First 3 Rows:")
print(df.head(3).to_string(index=False))

print()
print("--- 3. Salary Summary & Bonus Column ---")
print(f"Average Salary: {df['Salary'].mean():.2f}")
print("Highest Salary:", df["Salary"].max())
print("Lowest Salary :", df["Salary"].min())

df["Bonus"] = df["Salary"] * 0.10
print()
print("Updated Table with 10% Bonus:")
print(df.to_string(index=False))

print()
dept = input("Enter Department to search (IT / HR / Finance): ").strip()
filtered = df[df["Department"] == dept]
print()
print(f"--- Employees in '{dept}' Department ---")
if len(filtered) > 0:
    print(filtered.to_string(index=False))
else:
    print("No employees found in that department.")
