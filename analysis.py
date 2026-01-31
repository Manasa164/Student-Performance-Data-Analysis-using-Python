import pandas as pd
import numpy as np

# Load data
df = pd.read_csv("students.csv")

print("Original Data:")
print(df)

# Calculate total and average marks
df["Total"] = df["Maths"] + df["Science"] + df["English"]
df["Average"] = np.round(df["Total"] / 3, 2)

print("\nData with Total and Average:")
print(df)

# Find class average
class_average = df["Average"].mean()
print("\nClass Average Marks:", class_average)

# Students who scored above class average
above_avg_students = df[df["Average"] > class_average]

print("\nStudents Above Class Average:")
print(above_avg_students)

# Subject-wise average
subject_avg = df[["Maths", "Science", "English"]].mean()

print("\nSubject-wise Average Marks:")
print(subject_avg)
