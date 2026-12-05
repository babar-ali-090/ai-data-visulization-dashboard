import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

st.set_page_config(page_title="Data Visualization Dashboard", page_icon="📊", layout="wide")

st.title("📊 Interactive Data Visualization Dashboard")
st.caption("Upload a CSV file, explore key statistics, and interact with four visualizations.")

sns.set_theme(style="whitegrid")

SAMPLE_FILE = Path(__file__).parent / "data" / "sample_sales.csv"

@st.cache_data
def load_csv(file_or_path):
    return pd.read_csv(file_or_path)

def clean_data(data):
    data = data.copy()
    data.columns = [str(c).strip() for c in data.columns]
    data = data.dropna(how="all")
    return data

# Sidebar: data source
st.sidebar.header("1. Choose your data")
uploaded_file = st.sidebar.file_uploader("Upload a CSV file", type=["csv"])
try:
    if uploaded_file is not None:
        df = load_csv(uploaded_file)
        source_name = uploaded_file.name
    else:
        df = load_csv(SAMPLE_FILE)
        source_name = "sample_sales.csv"
except Exception as exc:
    st.error(f"Could not read the CSV file: {exc}")
    st.stop()

df = clean_data(df)
if df.empty:
    st.warning("The selected CSV contains no usable rows.")
    st.stop()

st.sidebar.success(f"Loaded: {source_name}")
st.sidebar.write(f"Rows: **{len(df):,}** | Columns: **{len(df.columns)}**")

numeric_cols = df.select_dtypes(include="number").columns.tolist()
categorical_cols = df.select_dtypes(include=["object", "category", "bool"]).columns.tolist()

# Sidebar: interactive filtering
st.sidebar.header("2. Filter the data")
filtered = df.copy()
if categorical_cols:
    category_col = st.sidebar.selectbox("Category column", categorical_cols)
    category_values = sorted(filtered[category_col].dropna().astype(str).unique().tolist())
    selected_values = st.sidebar.multiselect(
        "Choose category values", category_values, default=category_values
    )
    filtered = filtered[filtered[category_col].astype(str).isin(selected_values)]
else:
    category_col = None
    st.sidebar.info("No text/category column found; category filter is unavailable.")

if filtered.empty:
    st.warning("No rows match the selected filters. Change the filters in the sidebar.")
    st.stop()

st.subheader("Dataset overview")
m1, m2, m3 = st.columns(3)
m1.metric("Rows after filtering", f"{len(filtered):,}")
m2.metric("Columns", f"{len(filtered.columns):,}")
m3.metric("Missing values", f"{int(filtered.isna().sum().sum()):,}")

with st.expander("Preview dataset", expanded=True):
    st.dataframe(filtered.head(20), use_container_width=True)

# Summary statistics
st.subheader("Descriptive statistics")
if numeric_cols:
    st.dataframe(filtered[numeric_cols].describe().T.round(2), use_container_width=True)
else:
    st.info("No numeric columns are available for descriptive statistics.")

# Chart controls
st.subheader("Visualizations")
if not numeric_cols:
    st.warning("At least one numeric column is needed to create the requested charts.")
    st.stop()

default_metric = numeric_cols[0]
metric = st.selectbox("Select a numeric column for the charts", numeric_cols, index=0)

left, right = st.columns(2)

# 1. Bar chart
with left:
    st.markdown("#### 1. Bar chart — compare categories")
    if category_col:
        bar_data = filtered.groupby(category_col, dropna=False)[metric].sum().sort_values(ascending=False)
        fig, ax = plt.subplots(figsize=(8, 4))
        sns.barplot(x=bar_data.index.astype(str), y=bar_data.values, ax=ax)
        ax.set_xlabel(category_col)
        ax.set_ylabel(f"Total {metric}")
        ax.tick_params(axis="x", rotation=35)
        fig.tight_layout()
        st.pyplot(fig)
        plt.close(fig)
    else:
        st.info("A category column is required for the bar chart.")

# 2. Line chart
with right:
    st.markdown("#### 2. Line chart — show a trend")
    date_candidates = [c for c in filtered.columns if "date" in c.lower() or "time" in c.lower()]
    line_x_options = date_candidates + [c for c in filtered.columns if c not in date_candidates]
    line_x = st.selectbox("X-axis for line chart", line_x_options, key="line_x")
    line_data = filtered[[line_x, metric]].dropna().copy()
    if not line_data.empty:
        line_data[line_x] = line_data[line_x].astype(str)
        line_data = line_data.groupby(line_x, as_index=False)[metric].mean()
        fig, ax = plt.subplots(figsize=(8, 4))
        sns.lineplot(data=line_data, x=line_x, y=metric, marker="o", ax=ax)
        ax.tick_params(axis="x", rotation=35)
        ax.set_ylabel(f"Average {metric}")
        fig.tight_layout()
        st.pyplot(fig)
        plt.close(fig)
    else:
        st.info("Not enough data for a line chart.")

# 3. Pie chart
with left:
    st.markdown("#### 3. Pie chart — show category proportions")
    if category_col:
        pie_data = filtered.groupby(category_col, dropna=False)[metric].sum().sort_values(ascending=False)
        if len(pie_data) > 8:
            pie_data = pd.concat([pie_data.iloc[:7], pd.Series({"Other": pie_data.iloc[7:].sum()})])
        if pie_data.sum() > 0:
            fig, ax = plt.subplots(figsize=(7, 4))
            ax.pie(pie_data.values, labels=pie_data.index.astype(str), autopct="%1.1f%%", startangle=90)
            ax.axis("equal")
            fig.tight_layout()
            st.pyplot(fig)
            plt.close(fig)
        else:
            st.info("The selected numeric column has no positive total to display.")
    else:
        st.info("A category column is required for the pie chart.")

# 4. Histogram
with right:
    st.markdown("#### 4. Histogram — show numeric distribution")
    hist_bins = st.slider("Number of histogram bins", min_value=5, max_value=40, value=15)
    values = filtered[metric].dropna()
    if not values.empty:
        fig, ax = plt.subplots(figsize=(8, 4))
        sns.histplot(values, bins=hist_bins, kde=True, ax=ax)
        ax.set_xlabel(metric)
        ax.set_ylabel("Frequency")
        fig.tight_layout()
        st.pyplot(fig)
        plt.close(fig)
    else:
        st.info("No numeric values are available for the histogram.")

# Download
st.subheader("Download")
csv_bytes = filtered.to_csv(index=False).encode("utf-8")
st.download_button(
    "⬇️ Download filtered data as CSV",
    data=csv_bytes,
    file_name="filtered_data.csv",
    mime="text/csv",
)
st.caption("Tip: Replace the sample file by uploading your own CSV from the sidebar.")
