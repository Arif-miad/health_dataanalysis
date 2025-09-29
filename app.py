import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# =========================
# 1. Page Config
# =========================
st.set_page_config(
    page_title="Healthy Eating Dashboard",
    page_icon="🥗",
    layout="wide"
)


# =========================
# 2. Load Data
# =========================
@st.cache_data
def load_data():
    df = pd.read_csv("data/healthy_eating_dataset.csv")
    return df

df = load_data()


# =========================
# 3. Sidebar
# =========================
st.sidebar.header("⚙️ Controls")

# Filters
selected_cuisine = st.sidebar.multiselect("Select Cuisine", options=df['cuisine'].unique(), default=df['cuisine'].unique())
selected_meal = st.sidebar.multiselect("Select Meal Type", options=df['meal_type'].unique(), default=df['meal_type'].unique())
selected_diet = st.sidebar.multiselect("Select Diet Type", options=df['diet_type'].unique(), default=df['diet_type'].unique())

# Apply filters
df_filtered = df[
    (df['cuisine'].isin(selected_cuisine)) &
    (df['meal_type'].isin(selected_meal)) &
    (df['diet_type'].isin(selected_diet))
]


# =========================
# 4. Title
# =========================
st.markdown("""
<h2 style="color:white; background-color:teal; padding:12px; border-radius:10px; text-align:center;">
🥗 Exploratory Data Analysis & Visualization Dashboard
</h2>
""", unsafe_allow_html=True)

# 5. Dataset Overview
# =========================
st.subheader("📊 Dataset Overview")
st.write(df_filtered.head())

with st.expander("Dataset Info"):
    st.write(df_filtered.describe(include="all"))


# 6. KPI Cards
# =========================
st.subheader("📌 Key Insights")
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Meals", df_filtered.shape[0])
col2.metric("Avg Calories", round(df_filtered['calories'].mean(),2))
col3.metric("Avg Protein (g)", round(df_filtered['protein_g'].mean(),2))
col4.metric("Avg Rating ⭐", round(df_filtered['rating'].mean(),2))

# =========================
# 7. Visualizations
# =========================
st.subheader("📈 Visualizations")

# Calories Distribution
fig, ax = plt.subplots(figsize=(6,4))
sns.histplot(df_filtered['calories'], kde=True, color="skyblue", ax=ax)
ax.set_title("Calories Distribution")
st.pyplot(fig)

# Cuisine Countplot
fig, ax = plt.subplots(figsize=(8,4))
sns.countplot(y='cuisine', data=df_filtered, palette="viridis", ax=ax)
ax.set_title("Cuisine Popularity")
st.pyplot(fig)




# Diet Type Distribution
fig, ax = plt.subplots(figsize=(6,4))
sns.countplot(x='diet_type', data=df_filtered, palette="coolwarm", ax=ax)
ax.set_title("Diet Type Distribution")
st.pyplot(fig)

# Correlation Heatmap
fig, ax = plt.subplots(figsize=(10,6))
sns.heatmap(df_filtered.corr(numeric_only=True), annot=True, cmap="coolwarm", fmt=".2f", ax=ax)
ax.set_title("Correlation Heatmap")
st.pyplot(fig)


# =========================
# 8. Ratings by Cuisine
# =========================
st.subheader("⭐ Average Rating by Cuisine")
avg_rating = df_filtered.groupby("cuisine")["rating"].mean().sort_values()
fig, ax = plt.subplots(figsize=(8,4))
avg_rating.plot(kind="bar", color="teal", ax=ax)
ax.set_title("Average Rating by Cuisine")
st.pyplot(fig)



  