
import pandas as pd

n = int(input())

records = []

for _ in range(n):
    data = input().split()

    name = data[0]
    mark1 = float(data[1])
    mark2 = float(data[2])
    mark3 = float(data[3])
    attendance = float(data[4])

    average = (mark1 + mark2 + mark3) / 3

    records.append({
        "Name": name,
        "Mark1": mark1,
        "Mark2": mark2,
        "Mark3": mark3,
        "Attendance": attendance,
        "Average": average
    })

df = pd.DataFrame(records)

df["Result"] = (
    (df[["Mark1", "Mark2", "Mark3"]] >= 40).all(axis=1)
    & (df["Attendance"] >= 75)
).map({True: "Pass", False: "Fail"})

class_average = df["Average"].mean()

topper = df.loc[df["Average"].idxmax()]

pass_count = int((df["Result"] == "Pass").sum())

failed = df.loc[df["Result"] == "Fail", "Name"].tolist()

print(f"Class Average: {class_average:.2f}")
print("Topper:", topper["Name"])
print(f"Highest Average: {topper['Average']:.2f}")
print("Number of Pass Students:", pass_count)
print("Failed Students:", ", ".join(failed) if failed else "None")

df.to_csv("student_report.csv", index=False)

print("Saved: student_report.csv")
