import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from filters import apply_filters
import charts

st.set_page_config(page_title="SuperStore Sales EDA Dashboard", layout="wide")

@st.cache_data
def load_data():
    df = pd.read_csv("data/SuperStoreOrders.csv/SuperStoreOrders.csv", encoding="latin1")
    df = df.drop_duplicates()
    return df

df = load_data()

st.title("SuperStore Sales EDA Dashboard")
st.write("Interactive visualization dashboard exploring sales trends, distributions, and correlations.")

# Linked sidebar filters
filtered_df = apply_filters(df)

if filtered_df.empty:
    st.warning("No data matches your current filters. Click 'Reset / Clear Filters' in the sidebar.")
    st.stop()

num_cols = filtered_df.select_dtypes(include='number').columns.tolist()
cat_cols = filtered_df.select_dtypes(include='object').columns.tolist()
date_cols = [c for c in filtered_df.columns if "date" in c.lower()]

n1 = num_cols[0]
n2 = num_cols[1] if len(num_cols) > 1 else num_cols[0]
c1 = cat_cols[0]
c2 = cat_cols[1] if len(cat_cols) > 1 else cat_cols[0]
d1 = date_cols[0] if date_cols else None

# KPI Cards
k1, k2, k3, k4 = st.columns(4)
k1.metric("Total Records", f"{len(filtered_df):,}")
k2.metric(f"Average {n1}", f"{filtered_df[n1].mean():,.2f}")
k3.metric(f"Highest {n1}", f"{filtered_df[n1].max():,.2f}")
k4.metric(f"Lowest {n1}", f"{filtered_df[n1].min():,.2f}")

st.markdown("---")

# Section 1: Category Breakdowns
st.subheader("1. Category Breakdowns")
col1, col2 = st.columns(2)
with col1:
    fig = charts.pie_chart(filtered_df, c1)
    st.pyplot(fig); plt.close(fig)
with col2:
    fig = charts.bar_chart(filtered_df, c2, n1)
    st.pyplot(fig); plt.close(fig)

col3, col4 = st.columns(2)
with col3:
    fig = charts.count_plot(filtered_df, c1)
    st.pyplot(fig); plt.close(fig)
with col4:
    fig = charts.box_plot(filtered_df, c1, n1)
    st.pyplot(fig); plt.close(fig)

# Section 2: Time Trends
if d1:
    st.subheader("2. Time Trends")
    col5, col6 = st.columns(2)
    with col5:
        fig = charts.line_chart(filtered_df, d1, n1)
        st.pyplot(fig); plt.close(fig)
    with col6:
        fig = charts.area_chart(filtered_df, d1, n1)
        st.pyplot(fig); plt.close(fig)

# Section 3: Distributions & Correlations
st.subheader("3. Distributions & Correlations")
col7, col8 = st.columns(2)
with col7:
    fig = charts.histogram(filtered_df, n1)
    st.pyplot(fig); plt.close(fig)
with col8:
    fig = charts.violin_plot(filtered_df, c1, n1)
    st.pyplot(fig); plt.close(fig)

col9, col10 = st.columns(2)
with col9:
    fig = charts.scatter_plot(filtered_df, n1, n2)
    st.pyplot(fig); plt.close(fig)
with col10:
    fig = charts.heatmap(filtered_df)
    st.pyplot(fig); plt.close(fig)

st.markdown("---")

# Filtered Dataset Preview
st.subheader("Filtered Dataset Preview")
selected_cols = st.multiselect(
    "Select columns for data preview",
    filtered_df.columns.tolist(),
    default=filtered_df.columns.tolist()[:8]
)
st.dataframe(filtered_df[selected_cols].head(50), use_container_width=True)