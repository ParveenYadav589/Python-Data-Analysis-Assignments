import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

n = int(input())
records = []

for _ in range(n):
    product, category, quantity, price = input().split()

    quantity = int(quantity)
    price = float(price)

    records.append({
        "Product": product,
        "Category": category,
        "Quantity": quantity,
        "Unit Price": price,
        "Revenue": quantity * price
    })

df = pd.DataFrame(records)

total_revenue = df["Revenue"].sum()

product_revenue = df.groupby("Product")["Revenue"].sum().sort_index()
top_product = product_revenue.idxmax()

category_summary = df.groupby("Category", as_index=False)["Revenue"].sum()
category_summary = category_summary.sort_values("Category")

print(f"Total Revenue: {total_revenue:.2f}")
print("Top Product:", top_product)

print("Category-wise Revenue:")
for _, row in category_summary.iterrows():
    print(f"{row['Category']}: {row['Revenue']:.2f}")

category_summary.to_csv("category_report.csv", index=False)

plt.figure(figsize=(8, 5))
sns.barplot(data=category_summary, x="Category", y="Revenue",
            order=category_summary["Category"])

plt.title("Category-wise Sales Revenue")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("category_sales.png")
plt.close()

print("Chart saved successfully.")
