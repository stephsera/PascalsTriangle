import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("2007-2023-PIT-Counts-by-State(2023).csv")

# Remove rows with missing states (e.g. territories)
 df = df[df["State"].notna()]

 # Age distribution chart
 age_columns = {
     "Under 18": "Overall Homeless - Under 18",
     "1824": "Overall Homeless - Age 18 to 24",
     "2534": "Overall Homeless - Age 25 to 34",
     "3544": "Overall Homeless - Age 35 to 44",
     "4554": "Overall Homeless - Age 45 to 54",
     "5564": "Overall Homeless - Age 55 to 64",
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
plt.savefig('age_distribution_2023.png')
plt.show()

 # Individuals Vs Families Vs Children chart
 categories = {
     "Individuals": "Overall Homeless Individuals",
     "People in Families": "Overall Homeless People in Families",
     "Children": "Overall Homeless - Under 18"
 }
 totals = {
     label: pd.to_numeric(df[col], errors="coerce").sum()
     for label, col in categories.items()
 }
 plt.figure()
 plt.bar(totals.keys(), totals.values())
 plt.title("Homeless Individuals vs Families vs Children")
 plt.ylabel("Number of People")
 plt.savefig('individuals_vs_families_2023.png')
 plt.show()

 # Sheltered Vs Unsheltered chart
 sheltered = pd.to_numeric(df["Sheltered Total Homeless"], errors="coerce").sum()
 unsheltered = pd.to_numeric(df["Unsheltered Homeless"], errors="coerce").sum()
 plt.figure()
 plt.bar(["Sheltered", "Unsheltered"], [sheltered, unsheltered])
 plt.title("Sheltered vs Unsheltered Homelessness")
 plt.ylabel("Number of People")
 plt.savefig('sheltered_vs_unsheltered_2023.png')
 plt.show()

 # Homeless Population by Race
 race_columns = {
     "White": "Overall Homeless - White Only",
     "Black or African American": "Overall Homeless - Black, African American, or African Only",
     "Asian": "Overall Homeless - Asian or Asian American Only",
     "American Indian / Alaska Native": "Overall Homeless - American Indian, Alaska Native, or Indigenous Only",
     "Native Hawaiian / Pacific Islander": "Overall Homeless - Native Hawaiian or Other Pacific Islander Only",
     "Multiple Races": "Overall Homeless - Multi-Racial Only"
 }
 race_totals = {
     label: pd.to_numeric(df[col], errors="coerce").sum()
     for label, col in race_columns.items()
 }
plt.figure()
plt.bar(race_totals.keys(), race_totals.values())
plt.title("Homeless Population by Race (Non-Hispanic)")
plt.xlabel("Race")
plt.ylabel("Number of People")
plt.xticks(rotation=45, ha="right")
plt.savefig('race_distribution_2023.png')
plt.show()