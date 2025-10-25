# ------------------------------
# Imports
# ------------------------------
import streamlit as st
import pandas as pd
import altair as alt

# ------------------------------
# CSS Styling
# ------------------------------

st.markdown("""
<style>
/* ---------------------------
   THEME TOKENS (tweak here)
--------------------------- */
:root {
  --app-grad-1: #005f63;
  --app-grad-2: #1e7b73;
  --app-grad-3: #4ca071;
  --app-grad-4: #9bc46a;

  --glass-bg: rgba(255,255,255,.10);
  --glass-bg-hover: rgba(255,255,255,.30);
  --glass-border: rgba(255,255,255,.25);
  --glass-border-hover: rgba(255,255,255,.35);
  --text-on-dark: #ffffff;

  --radius-xl: 14px;
  --pad-md: 1rem;

  --control-height: 48px;
}

/* ---------------------------
   APP BACKGROUND & BASE TEXT
--------------------------- */
.stApp {
  background: linear-gradient(180deg, var(--app-grad-1) 0%, var(--app-grad-2) 35%, var(--app-grad-3) 70%, var(--app-grad-4) 100%) !important;
  color: #f5fff8 !important;
}

/* Make markdown text white by default (you can scope if needed) */
div[data-testid="stMarkdownContainer"] p,
div[data-testid="stMarkdownContainer"] h1,
div[data-testid="stMarkdownContainer"] h2,
div[data-testid="stMarkdownContainer"] h3,
div[data-testid="stMarkdownContainer"] span {
  color: var(--text-on-dark) !important;
}

/* ---------------------------
   KPI METRICS
--------------------------- */
[data-testid="stMetric"]{
  background: var(--glass-bg);
  border: 1px solid var(--glass-border);
  border-radius: var(--radius-xl);
  padding: var(--pad-md);
}
[data-testid="stMetricValue"],
[data-testid="stMetricLabel"]{
  color: var(--text-on-dark) !important;
}

/* ---------------------------
   SELECTBOX (glassy)
--------------------------- */
div[data-baseweb="select"] > div{
  background: var(--glass-bg) !important;
  border: 1px solid var(--glass-border) !important;
  border-radius: var(--radius-xl) !important;
  padding: 0 var(--pad-md) !important;      /* horizontal only */
  min-height: var(--control-height);
  display: flex;
  align-items: center;                       /* keep text centered */
}

/* Value / input row */
div[data-baseweb="select"] div[role="combobox"]{
  display: flex !important;
  align-items: center !important;
  overflow: hidden !important;               /* prevent drop below */
}

/* Prevent overflow while keeping single line */
div[data-baseweb="select"] .st-ar,
div[data-baseweb="select"] .st-bm{
  overflow: hidden !important;
  text-overflow: ellipsis !important;
  white-space: nowrap !important;
}

/* Text & caret */
div[data-baseweb="select"] span,
div[data-baseweb="select"] input{
  color: var(--text-on-dark) !important;
}
div[data-baseweb="select"] svg{
  fill: var(--text-on-dark) !important;
}

/* ---------------------------
   TABS (containers + highlight)
--------------------------- */
div[data-baseweb="tab"] > div{
  background: var(--glass-bg) !important;
  border: 1px solid var(--glass-border) !important;
  border-radius: var(--radius-xl) !important;
  padding: var(--pad-md) !important;
  color: var(--text-on-dark);
}

div[data-baseweb="tab-highlight"]{
  background-color: #d4da79 !important;     /* tab underline/slider */
}

/* ---------------------------
   PILLS
--------------------------- */
button[data-testid^="stBaseButton-pills"]{
  background: var(--glass-bg) !important;
  border: 1px solid var(--glass-border) !important;
  border-radius: var(--radius-xl) !important;
  padding: var(--pad-md) !important;
  color: var(--text-on-dark) !important;
  transition: all .25s ease-in-out;
}
button[data-testid^="stBaseButton-pills"]:hover{
  background: var(--glass-bg-hover) !important;
  border-color: var(--glass-border-hover) !important;
}
button[kind="pillsActive"],
button[data-testid="stBaseButton-pillsActive"]{
  background: var(--glass-bg-hover) !important;
  border: 1px solid var(--glass-border) !important;
  border-radius: var(--radius-xl) !important;
  padding: var(--pad-md) !important;
  color: var(--text-on-dark) !important;
}

/* ---------------------------
   CHART BACKGROUND (Altair/Vega)
--------------------------- */
/* Use 0 for fully transparent; keep .15 for subtle glass tint */
svg.marks{
  background-color: rgba(0,0,0,.15) !important;
}
</style>
""", unsafe_allow_html=True)


# ------------------------------
# Header row (logos + title)
# ------------------------------
hl, hc, hr = st.columns([1, 2, 1], vertical_alignment="center")

with hl:
    # Left logo
    st.image('https://pouch.jumpshare.com/preview/wKAcHBN56WssTOii1KxP7YfkHlZbWqSYblHZ91YqlfKr27Khl2jCdgb58ds-NH9UU96Hh44vv7IS3d2EfXQHnFCRHSETOw8wySW-u22wITM')

with hc:
    center_col1, center_col2, center_col3 = st.columns([2, 2, 1])
    with center_col2:
        st.image(
            "https://pouch.jumpshare.com/preview/RHGKEDdku3pFtvPKytLY0U0Abq8ffV-vAnYxacbwthhisgzAZxOgdmWYU6rh6PweVqHHPllLmajh9ogiioPPPhze9diFVxmIgl-p95ySs7c",
            width=140,
        )

with hr:
    st.image('https://pouch.jumpshare.com/preview/qzcMms-ko5KIdwEESQDXwTwmn0ycYPrO_YO-zQS0Z3RHDPgYKRhPqqzkyY-d8x0fU96Hh44vv7IS3d2EfXQHnCx-UiFVDRgE1zu7FVTxfhY')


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

st.caption('Made with Passion 🚀 by Nouf Alroqi')
st.caption('DAL Health Datathon 2025')


# ------------------------------
# Footer row
# ------------------------------
footer_col = st.columns(1)[0]

with footer_col:
    st.image(
        "https://pouch.jumpshare.com/preview/XMGCPN8xmgbnJ0hdccigC-rU6Lh_N2CbtVMJXAQiNv6HPXcQcZddKJp5rQIGgqgjVqHHPllLmajh9ogiioPPPoW7gvEqo1fpxAy_YTBdYLc",
        use_container_width=False,
    )