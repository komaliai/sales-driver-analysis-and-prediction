import streamlit as st
import pandas as pd
import joblib

# ---------------- Page Configuration ----------------
st.set_page_config(
    page_title="Food & Beverage Sales Prediction",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Food & Beverage Sales Prediction Dashboard")

st.write(
    "Predict weekly sales using Machine Learning models."
)

# ---------------- Load Models ----------------

low_model = joblib.load("models/low_carb_model.pkl")
ethnic_model = joblib.load("models/ethnic_model.pkl")
chicken_model = joblib.load("models/chicken_model.pkl")

# ---------------- Load Data ----------------

final_data = pd.read_csv("data/final_dataset.csv")

opportunity_data = pd.read_csv("data/opportunity_score.csv")

# ---------------- Sidebar ----------------

st.sidebar.header("Prediction Inputs")

theme = st.sidebar.selectbox(
    "Select Theme",
    ["low carb", "ethnic & exotic", "chicken"]
)

search_volume = st.sidebar.number_input(
    "Google Search Volume",
    min_value=0.0,
    value=1000.0
)

total_posts = st.sidebar.number_input(
    "Social Media Posts",
    min_value=0.0,
    value=100.0
)

week_number = st.sidebar.number_input(
    "Week Number",
    min_value=1,
    max_value=53,
    value=1
)

year = st.sidebar.number_input(
    "Year",
    min_value=2016,
    max_value=2035,
    value=2024
)

# ---------------- Select Model ----------------

if theme == "low carb":
    model = low_model

elif theme == "ethnic & exotic":
    model = ethnic_model

else:
    model = chicken_model


# ---------------- Prediction Button ----------------

if st.sidebar.button("Predict Sales"):

    # Create input dataframe
    input_data = pd.DataFrame({
        "searchVolume": [search_volume],
        "total_post": [total_posts],
        "week_number": [week_number],
        "year_new": [year]
    })

    # Predict
    prediction = model.predict(input_data)[0]

    # Display Result
    st.success("Prediction Completed Successfully!")

    st.metric(
        label="Predicted Weekly Sales ($)",
        value=f"${prediction:,.2f}"
    )

# ==========================================================
# BUSINESS DASHBOARD
# ==========================================================

st.markdown("---")
st.header("📊 Business Dashboard")

# ---------- KPI Cards ----------

total_sales = final_data["sales_dollars"].sum()

total_units = final_data["sales_units"].sum()

total_themes = final_data["Claim Name"].nunique()

top_theme = (
    final_data.groupby("Claim Name")["sales_dollars"]
    .sum()
    .idxmax()
)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Total Sales",
        f"${total_sales:,.0f}"
    )

with col2:
    st.metric(
        "Sales Units",
        f"{total_units:,}"
    )

with col3:
    st.metric(
        "Themes",
        total_themes
    )

with col4:
    st.metric(
        "Top Theme",
        top_theme
    )

# ==========================================================
# WEEKLY SALES TREND
# ==========================================================

st.markdown("---")
st.subheader("📈 Weekly Sales Trend")

# Weekly Sales
weekly_sales = (
    final_data.groupby("system_calendar_key_N")["sales_dollars"]
    .sum()
    .reset_index()
)

# Convert to Date
weekly_sales["system_calendar_key_N"] = pd.to_datetime(
    weekly_sales["system_calendar_key_N"]
)

# Line Chart
st.line_chart(
    weekly_sales,
    x="system_calendar_key_N",
    y="sales_dollars"
)

# ==========================================================
# TOP OPPORTUNITY THEMES
# ==========================================================

st.markdown("---")
st.subheader("🏆 Top Opportunity Themes")

st.bar_chart(
    opportunity_data.set_index("Claim Name")["Opportunity_Score"]
)

# ==========================================================
# BUSINESS INSIGHTS
# ==========================================================

st.markdown("---")
st.subheader("💡 Business Insights")

# Highest Sales Theme
top_theme = (
    opportunity_data.sort_values(
        by="Opportunity_Score",
        ascending=False
    )
    .iloc[0]["Claim Name"]
)

# Highest Sales Value
top_sales = (
    final_data.groupby("Claim Name")["sales_dollars"]
    .sum()
    .max()
)

# Average Search Volume
avg_search = final_data["searchVolume"].mean()

# Average Social Posts
avg_posts = final_data["total_post"].mean()

st.success(f"🏆 Top Performing Theme: {top_theme}")

st.write(f"💰 Highest Total Sales: ${top_sales:,.0f}")

st.write(f"🔍 Average Google Search Volume: {avg_search:,.0f}")

st.write(f"📱 Average Social Media Posts: {avg_posts:,.0f}")

st.info("""
### 📌 Business Recommendation

• Continue investing in the highest-performing theme.

• Monitor seasonal sales trends for inventory planning.

• Search volume and social media should be considered supporting indicators,
  but historical sales and seasonal patterns are stronger predictors.

• The deployed Random Forest model achieved excellent predictive performance
  and can support weekly sales forecasting.
""")



