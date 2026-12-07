
import pandas as pd

n = int(input())

records = []

for _ in range(n):
    name, marks, attendance = input().split()

    records.append({
        "Name": name,
        "Marks": float(marks),
        "Attendance": float(attendance)
    })

df = pd.DataFrame(records)

eligible = df[
    (df["Marks"] >= 60) &
    (df["Attendance"] >= 75)
]

eligible = eligible.sort_values(
    by=["Marks", "Name"],
    ascending=[False, True]
)

if eligible.empty:
    print("No Eligible Students")
else:
    print("Eligible Students:")
    for _, row in eligible.iterrows():
        print(
            f'{row["Name"]} '
            f'{row["Marks"]:g} '
            f'{row["Attendance"]:g}'
        )

print("Total Eligible:", len(eligible))
 
