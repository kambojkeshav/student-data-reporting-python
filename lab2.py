import numpy as np
import pandas as pd

# ---------- DATA ----------
# (id, name, department, maths, python, dbms)  -> None means missing value
students = [
    (101, "Aarav", "BCA", 78, 85, 72),
    (102, "Diya", "BCA", 65, 70, 68),
    (103, "Rohan", "MCA", 88, 92, 85),
    (104, "Sneha", "BBA", 55, 60, None),
    (105, "Karan", "MCA", 91, 89, 94),
    (103, "Rohan", "MCA", 88, 92, 85),   # duplicate
    (106, "Priya", "BCA", None, 76, 80),
    (107, "Vikram", "BBA", 45, 52, 48),
]

sales = [
    ("Laptop", "North", 5, 55000),
    ("Mouse", "South", 40, 500),
    ("Laptop", "West", 3, 55000),
    ("Mouse", "East", 30, 500),
    ("Monitor", "North", 6, 12000),
    ("Monitor", "North", None, 12000),   # missing quantity
]


# ---------- PART A: PYTHON COLLECTIONS ----------
def part_a():
    print("\n--- PART A: Collections ---")

    # remove duplicates using a set
    unique = []
    seen = set()
    for s in students:
        if s not in seen:
            seen.add(s)
            unique.append(s)
    print("Records after removing duplicates:", len(unique))

    # unique departments (set)
    departments = set(s[2] for s in unique)
    print("Departments:", departments)

    # frequency of departments (dictionary)
    count = {}
    for s in unique:
        count[s[2]] = count.get(s[2], 0) + 1
    print("Students per department:", count)

    # filter: BCA students
    bca = [s[1] for s in unique if s[2] == "BCA"]
    print("BCA students:", bca)

    # sort by python marks (highest first)
    ranked = sorted(unique, key=lambda s: s[4], reverse=True)
    print("Ranking by Python marks:", [(s[1], s[4]) for s in ranked])


# ---------- PART B: NUMPY ----------
def part_b():
    print("\n--- PART B: NumPy ---")
    marks = np.array([[78, 85, 72],
                      [65, 70, 68],
                      [88, 92, 85],
                      [91, 89, 94]])

    print("Average per subject:", marks.mean(axis=0))
    print("Total per student  :", marks.sum(axis=1))
    print("Highest mark       :", marks.max())
    print("Lowest mark        :", marks.min())
    print("Percentage         :", marks.sum(axis=1) / 3)


# ---------- PART C: PANDAS ----------
def part_c():
    print("\n--- PART C: Pandas ---")

    # student data
    df = pd.DataFrame(students, columns=["id", "name", "dept", "maths", "python", "dbms"])
    print("Missing values:\n", df.isnull().sum())

    df = df.drop_duplicates()                       # remove duplicates
    df = df.fillna(df[["maths", "python", "dbms"]].mean())  # fill missing values

    df["total"] = df["maths"] + df["python"] + df["dbms"]
    df["percentage"] = (df["total"] / 3).round(2)

    print("\nCleaned data:\n", df)
    print("\nAverage percentage by department:\n", df.groupby("dept")["percentage"].mean())
    print("\nTopper:", df.loc[df["percentage"].idxmax(), "name"])

    # sales data
    sd = pd.DataFrame(sales, columns=["product", "region", "quantity", "price"])
    sd["quantity"] = sd["quantity"].fillna(sd["quantity"].mean())
    sd["revenue"] = sd["quantity"] * sd["price"]

    print("\nRevenue by product:\n", sd.groupby("product")["revenue"].sum())
    print("\nRevenue by region:\n", sd.groupby("region")["revenue"].sum())
    print("\nTotal revenue:", sd["revenue"].sum())


# ---------- MAIN ----------
part_a()
part_b()
part_c()
