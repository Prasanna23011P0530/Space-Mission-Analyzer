import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Space Mission Dashboard",
    layout="centered"
)

st.title("🚀 Space Mission Analytics Dashboard (1957–Present)")

# ---------------- LOAD DATA ----------------
df = pd.read_csv("data/space_missions.csv")

# Clean column names
df.columns = df.columns.str.strip()

# Create Year column
df['Year'] = pd.to_datetime(
    df['Datum'],
    errors='coerce'
).dt.year

# Remove invalid rows
df = df.dropna(subset=['Year'])

# Convert Year to integer
df['Year'] = df['Year'].astype(int)

# =====================================================
# SIDEBAR YEAR FILTER
# =====================================================

st.sidebar.header("📅 Select Year Range")

year_range = st.sidebar.slider(
    "Choose Years",
    int(df['Year'].min()),
    int(df['Year'].max()),
    (2000, 2020)
)

# Apply filter
df = df[
    (df['Year'] >= year_range[0]) &
    (df['Year'] <= year_range[1])
]

# ---------------- KPI SECTION ----------------
col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Missions",
    len(df)
)

col2.metric(
    "Successful Missions",
    len(df[df['Status Mission'] == "Success"])
)

col3.metric(
    "Countries Involved",
    df['Location'].nunique()
)

# =====================================================
# GRAPH 1 : TREND ANALYSIS
# =====================================================

st.markdown("## 📈 Space Mission Trend Over Time")

trend = df['Year'].value_counts().sort_index()

fig, ax = plt.subplots(figsize=(7,4))

trend.plot(
    ax=ax,
    marker='o'
)

ax.set_xlabel("Year")
ax.set_ylabel("Number of Missions")
ax.grid(True)

st.pyplot(fig)

# BIG SPACE
st.markdown(
    "<br><br><br><br><br>",
    unsafe_allow_html=True
)

# =====================================================
# GRAPH 2 : PIE CHART
# =====================================================

st.markdown("## 🎯 Mission Status Distribution")

status_counts = df['Status Mission'].value_counts().head(5)

total = status_counts.sum()

legend_labels = [
    f"{label} ({value/total*100:.1f}%)"
    for label, value in zip(
        status_counts.index,
        status_counts.values
    )
]

fig, ax = plt.subplots(figsize=(6,4))

wedges, texts = ax.pie(
    status_counts,
    startangle=90
)

# Legend on side
ax.legend(
    wedges,
    legend_labels,
    title="Mission Status",
    loc="center left",
    bbox_to_anchor=(1, 0.5)
)

st.pyplot(fig)

# BIG SPACE
st.markdown(
    "<br><br><br><br><br>",
    unsafe_allow_html=True
)

# =====================================================
# GRAPH 3 : TOP COMPANIES
# =====================================================

st.markdown("## 🏢 Top Space Companies")

top_companies = (
    df['Company Name']
    .value_counts()
    .head(10)
)

fig, ax = plt.subplots(figsize=(7,4))

top_companies.plot(
    kind='bar',
    ax=ax
)

ax.set_ylabel("Number of Missions")

plt.xticks(rotation=45)

st.pyplot(fig)

# BIG SPACE
st.markdown(
    "<br><br><br><br><br>",
    unsafe_allow_html=True
)

# =====================================================
# DATASET SECTION
# =====================================================

st.markdown("## 📊 Dataset")

st.dataframe(df)