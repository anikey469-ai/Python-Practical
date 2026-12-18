# Using a Pandas DataFrame of 20+ students across 5
# subjects, compute subject averages, total scores, and grade
# categories ( A/B/C/D/F). Generate and save three styled
# Matplotlib charts: (a) a grouped/colored Bar Chart
# comparing average marks per subject with value labels, (b) a
# Pie Chart displaying percentage grade distribution with
# exploded top slice, and (c) a Histogram showing the
# distribution of overall percentages. Include legends, grids,
# titles, and save each as a high-DPI .png.



import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Student data
data = {
    "Name": [f"Student{i}" for i in range(1, 26)],
    "Python": [85, 72, 90, 65, 55, 95, 78, 88, 45, 60,
               82, 91, 68, 74, 50, 87, 93, 62, 79, 84,
               70, 89, 56, 96, 76],
    "Java": [80, 68, 92, 70, 58, 88, 75, 90, 42, 65,
             85, 94, 72, 78, 52, 83, 96, 60, 81, 86,
             73, 91, 55, 98, 79],
    "Maths": [90, 75, 85, 60, 50, 92, 80, 86, 48, 62,
              88, 95, 70, 76, 54, 89, 91, 65, 83, 87,
              72, 94, 58, 97, 78],
    "English": [78, 82, 88, 72, 60, 90, 76, 84, 50, 68,
                86, 92, 74, 80, 55, 85, 94, 66, 79, 88,
                75, 91, 62, 96, 81],
    "Science": [88, 70, 94, 68, 52, 96, 82, 89, 46, 64,
                84, 93, 71, 77, 56, 90, 97, 63, 85, 89,
                74, 95, 59, 99, 80]
}

df = pd.DataFrame(data)

# Calculate subject averages
subjects = ["Python", "Java", "Maths", "English", "Science"]
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / 5

# Grade calculation
def grade(p):
    if p >= 90:
        return "A"
    elif p >= 75:
        return "B"
    elif p >= 60:
        return "C"
    elif p >= 40:
        return "D"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(grade)

print("Student Result:")
print(df)

print("\nSubject Averages:")
print(df[subjects].mean())

# Chart 1: Bar Chart
avg = df[subjects].mean()

plt.figure(figsize=(9, 5))
bars = plt.bar(subjects, avg,
               color=["skyblue", "orange", "green",
                      "pink", "purple"],
               label="Average Marks")

plt.bar_label(bars, fmt="%.1f")
plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.ylim(0, 110)
plt.legend()
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig("bar_chart.png", dpi=300)
plt.show()

# Chart 2: Pie Chart
grades = df["Grade"].value_counts().sort_index()

explode = [0.1 if g == grades.idxmax() else 0
           for g in grades.index]

plt.figure(figsize=(7, 7))
plt.pie(grades, labels=grades.index,
        autopct="%1.1f%%", explode=explode,
        startangle=90, shadow=True)

plt.title("Grade Distribution")
plt.legend(grades.index, title="Grades")
plt.savefig("pie_chart.png", dpi=300,
            bbox_inches="tight")
plt.show()

# Chart 3: Histogram
plt.figure(figsize=(8, 5))
plt.hist(df["Percentage"], bins=8,
         color="orange", edgecolor="black",
         label="Students")

plt.title("Distribution of Overall Percentages")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.legend()
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig("histogram.png", dpi=300)
plt.show()

print("\nAll three charts saved successfully!")
