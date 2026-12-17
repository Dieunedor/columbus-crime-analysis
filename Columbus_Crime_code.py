# -*- coding: utf-8 -*-
"""

PROJECT: Performing Crime Analysis to Identify Patterns and Trends
         in the City of Columbus, Ohio

AUTHOR: Dieunedor Nkwelle
COURSE: ITS-836-B01
DATE: Tue Nov 24 15:18:26 2026

README / HOW TO RUN THIS PROGRAM
--------------------------------
1. Install Anaconda, which includes Python, Pandas, and Matplotlib.
2. Place this Python file and Columbus_Crime_Cleaned.csv
   in the same project folder.
3. Open this file in Spyder.
4. Click Run (green triangle) or press F5.
5. The program displays analysis results in the console.
6. Five graphs are saved in the Graphs folder.

PROGRAM SECTIONS
----------------
Section 1: Import Python libraries.
Section 2: Load and inspect the Columbus dataset.
Section 3: Prepare the date information.
Section 4: Analyze incident categories.
Section 5: Analyze incidents over time.
Section 6: Analyze incidents by weekday.
Section 7: Analyze geographic distribution.
Section 8: Check missing values and repeated incident numbers.
Section 9: Generate and save five graphs.

DATA SOURCE
-----------
City of Columbus Open Data Portal:
https://opendata.columbus.gov/

The analysis uses the Columbus-only cleaned dataset.
"""

# ==========================================================
# SECTION 1: IMPORT LIBRARIES
# ==========================================================

import os
import pandas as pd
import matplotlib.pyplot as plt

# ==========================================================
# SECTION 2: LOAD THE DATASET
# ==========================================================

# Get the folder where this Python script is saved.
project_folder = os.path.dirname(os.path.abspath(__file__))

# Identify the dataset and graph output folder.
file_path = os.path.join(
    project_folder, "Columbus_Crime_Cleaned.csv"
)

graph_folder = os.path.join(project_folder, "Graphs")

# Create the Graphs folder if it does not already exist.
os.makedirs(graph_folder, exist_ok=True)

# Read the CSV file.
df = pd.read_csv(file_path, low_memory=False)

# Display basic dataset information.
print("\n========== DATASET OVERVIEW ==========")
print("Number of rows:", len(df))
print("Number of columns:", len(df.columns))
print("\nColumn names:")
print(df.columns.tolist())

# Confirm that the analysis is limited to Columbus.
print("\nCity distribution:")
print(df["City"].value_counts(dropna=False))

# ==========================================================
# SECTION 3: PREPARE DATE INFORMATION
# ==========================================================

# Convert the incident date column to datetime format.
# Invalid or missing dates are converted to NaT.
df["Occurred On"] = pd.to_datetime(
    df["Occurred On"], errors="coerce"
)

# Create year and month columns for time-based analysis.
df["Year"] = df["Occurred On"].dt.year
df["Month"] = df["Occurred On"].dt.month

print("\n========== DATE INFORMATION ==========")
print("Earliest incident date:", df["Occurred On"].min())
print("Latest incident date:", df["Occurred On"].max())
print("Missing incident dates:", df["Occurred On"].isna().sum())

# ==========================================================
# SECTION 4: ANALYZE INCIDENT CATEGORIES
# ==========================================================

# Count the number of records in each incident category.
category_counts = df["General Subject"].value_counts()

print("\n========== INCIDENT CATEGORIES ==========")
print(category_counts.head(20))

print("\nTop 10 incident categories:")
print(category_counts.head(10))

# ==========================================================
# SECTION 5: ANALYZE INCIDENTS OVER TIME
# ==========================================================

# Calculate the number of records for each year.
annual_counts = df.groupby("Year").size()

print("\n========== INCIDENTS BY YEAR ==========")
print(annual_counts)

# Compare the complete years 2024 and 2025.
annual_comparison = df[
    df["Year"].isin([2024, 2025])
].groupby("Year").size()

print("\n2024 versus 2025:")
print(annual_comparison)

# Calculate monthly incident counts.
monthly_counts = df.groupby("Month").size()

month_names = {
    1: "January", 2: "February", 3: "March",
    4: "April", 5: "May", 6: "June",
    7: "July", 8: "August", 9: "September",
    10: "October", 11: "November", 12: "December"
}

monthly_counts.index = monthly_counts.index.map(month_names)

print("\n========== INCIDENTS BY MONTH ==========")
print(monthly_counts)

# Compare monthly counts for 2024, 2025, and 2026.
recent_data = df[
    df["Year"].isin([2024, 2025, 2026])
].copy()

recent_monthly = recent_data.groupby(
    ["Year", "Month"]
).size().unstack(fill_value=0)

recent_monthly.columns = [
    month_names.get(month, month)
    for month in recent_monthly.columns
]

print("\n========== MONTHLY COMPARISON ==========")
print(recent_monthly)

# ==========================================================
# SECTION 6: ANALYZE INCIDENTS BY WEEKDAY
# ==========================================================

weekday_order = [
    "Monday", "Tuesday", "Wednesday",
    "Thursday", "Friday", "Saturday", "Sunday"
]

weekday_counts = (
    df["Occurred Weekday"]
    .value_counts()
    .reindex(weekday_order)
)

print("\n========== INCIDENTS BY WEEKDAY ==========")
print(weekday_counts)

# ==========================================================
# SECTION 7: ANALYZE GEOGRAPHIC DISTRIBUTION
# ==========================================================

# Count incidents by Columbus Community.
community_counts = (
    df["Columbus Community"]
    .value_counts()
)

print("\n========== TOP 20 COLUMBUS COMMUNITIES ==========")
print(community_counts.head(20))

# Count incidents by ZIP Code.
zip_counts = df["ZIP Code"].value_counts()

print("\n========== TOP 20 ZIP CODES ==========")
print(zip_counts.head(20))

# ==========================================================
# SECTION 8: DATA QUALITY CHECKS
# ==========================================================

# Identify missing values in each column.
print("\n========== MISSING VALUES ==========")
print(df.isnull().sum())

# Count exact duplicate rows across all columns.
exact_duplicates = df.duplicated().sum()

print("\nExact duplicate rows:", exact_duplicates)

# Identify records with repeated incident numbers.
repeated_incidents = df[
    df["Incident Number"].notna()
    & df.duplicated(
        subset=["Incident Number"], keep=False
    )
]

print(
    "\nRecords associated with repeated incident numbers:",
    len(repeated_incidents)
)

# Repeated incident numbers are not automatically deleted.
# Separate records may share an incident number without
# being exact duplicate rows.

# ==========================================================
# SECTION 9: CREATE AND SAVE FIVE GRAPHS
# ==========================================================

# GRAPH 1: Top 10 incident categories.

plt.figure(figsize=(12, 6))

category_counts.head(10).sort_values().plot(
    kind="barh"
)

plt.title("Top 10 Reported Incident Categories in Columbus")
plt.xlabel("Number of Incidents")
plt.ylabel("Incident Category")
plt.tight_layout()

plt.savefig(
    os.path.join(graph_folder, "Graph1_Incident_Categories.png"),
    dpi=300
)

plt.show()


# GRAPH 2: Annual comparison for 2024 and 2025.

plt.figure(figsize=(8, 5))

annual_comparison.plot(kind="bar")

plt.title("Reported Incidents in Columbus: 2024 vs. 2025")
plt.xlabel("Year")
plt.ylabel("Number of Incidents")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(
    os.path.join(graph_folder, "Graph2_Annual_Incidents.png"),
    dpi=300
)

plt.show()


# GRAPH 3: Monthly comparison for 2024, 2025, and 2026.

recent_monthly.T.plot(
    kind="line",
    marker="o",
    figsize=(12, 6)
)

plt.title("Monthly Reported Incidents in Columbus")
plt.xlabel("Month")
plt.ylabel("Number of Incidents")
plt.xticks(rotation=45)
plt.legend(title="Year")
plt.tight_layout()

plt.savefig(
    os.path.join(graph_folder, "Graph3_Monthly_Incidents.png"),
    dpi=300
)

plt.show()


# GRAPH 4: Incidents by day of the week.

plt.figure(figsize=(10, 5))

weekday_counts.plot(kind="bar")

plt.title("Reported Incidents by Day of the Week")
plt.xlabel("Day of the Week")
plt.ylabel("Number of Incidents")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    os.path.join(graph_folder, "Graph4_Weekday_Incidents.png"),
    dpi=300
)

plt.show()


# GRAPH 5: Top 10 Columbus communities.

plt.figure(figsize=(12, 6))

community_counts.head(10).sort_values().plot(
    kind="barh"
)

plt.title("Top 10 Columbus Communities by Recorded Incidents")
plt.xlabel("Number of Incidents")
plt.ylabel("Columbus Community")
plt.tight_layout()

plt.savefig(
    os.path.join(graph_folder, "Graph5_Community_Incidents.png"),
    dpi=300
)

plt.show()


# ==========================================================
# PROGRAM COMPLETION
# ==========================================================

print("\n========== ANALYSIS COMPLETED ==========")
print("Dataset analyzed:", file_path)
print("Total records analyzed:", len(df))
print("Graphs saved in:", graph_folder)
print("All five graphs were generated successfully.")
