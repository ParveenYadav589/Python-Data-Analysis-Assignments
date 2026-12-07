
import pandas as pd

n = int(input())

records = []

for _ in range(n):
    category, value = input().split()

    records.append({
        "Category": category,
        "Value": value
    })

df = pd.DataFrame(records)

df["Value"] = pd.to_numeric(
    df["Value"].replace("NA", pd.NA),
    errors="coerce"
)

missing_count = int(df["Value"].isna().sum())

category_means = df.groupby("Category")["Value"].transform("mean")

df["Value"] = df["Value"].fillna(category_means)

summary = df.groupby("Category")["Value"].mean().sort_index()

df.to_csv("cleaned_data.csv", index=False)

print("Missing Values Filled:", missing_count)
print("Category Averages:")

for category, average in summary.items():
    print(f"{category}: {average:.2f}")

print("Saved: cleaned_data.csv")
