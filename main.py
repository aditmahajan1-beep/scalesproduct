import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os

# Show current directory
print("Current Folder:", os.getcwd())
print("Files in Folder:", os.listdir())

# Full file path (replace if needed)
file_path = os.path.join(os.getcwd(), "sales_data.csv")

# Load CSV
df = pd.read_csv(file_path)

print("\nData Loaded Successfully:\n")
print(df.head())

# Add Revenue column
df["Revenue"] = df["Units_Sold"] * df["Price"]

# Total Revenue
total_revenue = np.sum(df["Revenue"])
print("\nTotal Revenue:", total_revenue)

# Plot
plt.figure()
plt.bar(df["Product"], df["Revenue"])
plt.title("Revenue by Product")
plt.show()
