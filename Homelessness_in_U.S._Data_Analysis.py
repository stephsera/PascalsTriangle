import pandas as pd
import matplotlib.pyplot as plt
plt.ion()


df = pd.read_csv("2007-2023-PIT-Counts-by-State(2023).csv")

# Remove rows with missing states (e.g. territories)
df = df[df["State"].notna()]

# Age distribution chart
age_columns = {
    "Under 18": "Overall Homeless - Under 18",
    "18-24": "Overall Homeless - Age 18 to 24",
    "25-34": "Overall Homeless - Age 25 to 34",
    "35-44": "Overall Homeless - Age 35 to 44",
    "45-54": "Overall Homeless - Age 45 to 54",
    "55-64": "Overall Homeless - Age 55 to 64",
    "65+": "Overall Homeless - Over 64"
}

age_totals = {
    label: pd.to_numeric(df[col], errors="coerce").sum()
    for label, col in age_columns.items()
}

plt.figure()
plt.bar(age_totals.keys(), age_totals.values())
plt.title("Homeless Population by Age Group (U.S.)")
plt.xlabel("Age Group")
plt.ylabel("Number of People")
plt.xticks(rotation=45)
plt.savefig('age_distribution.png')
plt.show()
plt.close()

