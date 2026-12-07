
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

n = int(input())

records = []

for _ in range(n):
    label, sales = input().split()

    records.append({
        "Label": label,
        "Sales": float(sales)
    })

df = pd.DataFrame(records)

total = df["Sales"].sum()
highest = df.loc[df["Sales"].idxmax()]

print(f"Total Sales: {total:.2f}")
print("Highest Sales Label:", highest["Label"])
print(f"Highest Sales Value: {highest['Sales']:.2f}")

# Matplotlib Line Chart
plt.figure(figsize=(8, 5))
plt.plot(df["Label"], df["Sales"], marker="o")
plt.title("Sales Line Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_line.png")
plt.close()

# Seaborn Bar Chart
plt.figure(figsize=(8, 5))
sns.barplot(
    data=df,
    x="Label",
    y="Sales",
    order=df["Label"].tolist()
)
plt.title("Sales Bar Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_bar.png")
plt.close()

print("Charts saved: sales_line.png and sales_bar.png")
