# ------------------------------
# Imports
# ------------------------------
import streamlit as st
import pandas as pd
import altair as alt

# ------------------------------
# Page Config & Header
# ------------------------------
st.set_page_config(page_title="Health Datathon App", layout="wide")

st.title('User Food Preferences')
st.markdown('This dashboard contains 5,000 **synthetic** user records with information about favorite cuisine type, gender, age, and city.')

st.divider()

# ------------------------------
# Import your data
# ------------------------------

# Caching data is a best practice to prevent loading the data with every click
@st.cache_data
def load_data():
    return pd.read_csv("user_preferences.csv")

df = load_data()

# ------------------------------
# Set Session State Default Values
# ------------------------------

# Initialize session_state
st.session_state.setdefault("selected_city", "All")
st.session_state.setdefault("selected_cuisine", "All")
st.session_state.setdefault("kpi_values", [0, 0.0, 0.0])

st.session_state.setdefault("df_filtered", df.copy())

# ------------------------------
# KPI cards
# ------------------------------

# Create KPI Cards
k1, k2, k3 = st.columns(3)
with k1:
    st.metric("Users", st.session_state.kpi_values[0])
with k2:
    st.metric("Male", f"{st.session_state.kpi_values[1]:.1f}%")
with k3:
    st.metric("Female", f"{st.session_state.kpi_values[2]:.1f}%")

# Space
st.markdown("")


# ------------------------------
# Define Dynamic KPI Variables
# ------------------------------

def update_kpi_values():

    # Read selected filters
    city = st.session_state["selected_city"]
    cuisine = st.session_state["selected_cuisine"]

    df_filtered = df.copy()

    # Filter values with user input
    if city != "All":
        df_filtered = df_filtered[df_filtered["city"] == city]
    if cuisine != "All":
        df_filtered = df_filtered[df_filtered["favorite_cuisine"] == cuisine]

    # Calculate KPIs
    users_count = df_filtered["user_id"].nunique()
    vc = df_filtered["gender"].value_counts(normalize=True)
    male_pct = float(vc.get("Male", 0) * 100)
    female_pct = float(vc.get("Female", 0) * 100)

    # Update KPIs & filtered dataframe
    st.session_state["kpi_values"] = [users_count, male_pct, female_pct]
    st.session_state["df_filtered"] = df_filtered

# Compute before showing KPIs (so top numbers aren't zero on first load)
update_kpi_values()


# ------------------------------
# Filters
# ------------------------------

# Read filter values
CITIES = ["All"] + sorted(df["city"].unique().tolist())
CUISINES = ["All"] + sorted(df["favorite_cuisine"].unique().tolist())

# Split page into 2 sides
left, right = st.columns([1, 2], gap="large")

with left:
    st.subheader("Filters")
    st.selectbox(
        "Select a city",
        CITIES,
        key="selected_city",
        on_change=update_kpi_values,
    )

    st.pills(
        "Select a cuisine",
        CUISINES,
        key="selected_cuisine",
        on_change=update_kpi_values,
    )



# ------------------------------
# Charts
# ------------------------------

def build_gender_chart():
    # Pie-style bar
            g = df_filtered.groupby("gender", as_index=False).size().rename(columns={"size": "count"})

            chart = (
                alt.Chart(g)
                .mark_arc()
                .encode(
                    theta="count:Q",
                    color=alt.Color(
                        "gender:N",
                        legend=alt.Legend(title="Gender"),
                        scale=alt.Scale(domain=["Male", "Female"], range=["#A0CCFF", "#FFBBEC"])),  # custom colors
                    tooltip=["gender", "count"]
                )
                .properties(height=380)
            )
            st.altair_chart(chart, use_container_width=True)

def build_age_chart():
     # Age distribution: 2 bars per bucket (Male/Female)
        # Build dynamic bins based on data
        chart = (
            alt.Chart(df_filtered)
            .mark_bar()
            .encode(
                x=alt.X("age:Q", bin=alt.Bin(maxbins=12), title="Age"),
                y=alt.Y("count():Q", title="Users"),
                color=alt.Color(
                            "gender:N",
                            legend=alt.Legend(title="Gender"),
                            scale=alt.Scale(
                                domain=["Male", "Female"],
                                range=["#A0CCFF", "#FFBBEC"]
                            )
                        ),

                tooltip=[alt.Tooltip("gender:N"), alt.Tooltip("count():Q", title="Users")]
            )
            .properties(height=380)
        )
        st.altair_chart(chart, use_container_width=True)


with right:
    st.subheader("Charts")

    tab1, tab2 = st.tabs(["Gender Distribution", "Age Distribution"])

    # Filter df using selections
    df_filtered = st.session_state["df_filtered"]

    with tab1:
        build_gender_chart()
    with tab2:
        build_age_chart()

st.divider()

st.caption('Made with passion 🚀 by Nouf Alroqi')
st.caption('DAL Health Datathon 2025')