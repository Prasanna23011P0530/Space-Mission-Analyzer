import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("../data/space_missions.csv")

# Clean column names
df.columns = df.columns.str.strip()

# Create Year (important for safety)
df['Year'] = pd.to_datetime(df['Datum'], errors='coerce').dt.year

df = df.dropna(subset=['Year'])
df['Year'] = df['Year'].astype(int)

# -------------------- INSIGHT 1 --------------------
print("📊 Total Missions:", len(df))
print("📅 Year Range:", df['Year'].min(), "to", df['Year'].max())

# -------------------- INSIGHT 2 --------------------
print("\n🌍 Top Countries:")
print(df['Location'].value_counts().head())

# -------------------- INSIGHT 3 --------------------
print("\n🏢 Top Companies:")
print(df['Company Name'].value_counts().head())

# -------------------- TREND ANALYSIS --------------------
launches = df['Year'].value_counts().sort_index()

plt.figure(figsize=(10,5))
launches.plot(marker='o')

plt.title("🚀 Space Missions Trend (1957–Present)")
plt.xlabel("Year")
plt.ylabel("Number of Launches")
plt.grid(True)

plt.show()

# -------------------- STATUS ANALYSIS --------------------
df['Status Mission'].value_counts().plot(kind='bar')
plt.title("🎯 Mission Status Distribution")
plt.show()