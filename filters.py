import streamlit as st
import pandas as pd

def apply_filters(df):
    st.sidebar.header("Dashboard Filters")

    # Reset / Clear Filters button
    if st.sidebar.button("Reset / Clear Filters"):
        for key in list(st.session_state.keys()):
            del st.session_state[key]
        st.rerun()

    filtered_df = df.copy()

    # 1. Search / Text Filter
    search_query = st.sidebar.text_input("Search Keyword", key="search")
    if search_query:
        mask = filtered_df.astype(str).apply(
            lambda x: x.str.contains(search_query, case=False, na=False)
        ).any(axis=1)
        filtered_df = filtered_df[mask]

    # 2. Date / Time Range Filter
    date_cols = [c for c in df.columns if "date" in c.lower()]
    if date_cols:
        dcol = date_cols[0]
        filtered_df[dcol] = pd.to_datetime(filtered_df[dcol], errors='coerce')
        min_d, max_d = filtered_df[dcol].min(), filtered_df[dcol].max()
        if pd.notnull(min_d) and pd.notnull(max_d):
            date_range = st.sidebar.date_input(
                f"Date Range ({dcol})",
                value=(min_d.date(), max_d.date()),
                key="date_range"
            )
            if len(date_range) == 2:
                filtered_df = filtered_df[
                    (filtered_df[dcol].dt.date >= date_range[0]) &
                    (filtered_df[dcol].dt.date <= date_range[1])
                ]

    # 3. Category Filter (Dropdown)
    cat_cols = df.select_dtypes(include='object').columns.tolist()
    if cat_cols:
        c1 = cat_cols[0]
        opts = ["All"] + sorted(df[c1].dropna().unique().tolist())
        selected_cat = st.sidebar.selectbox(f"Select {c1}", opts, key="cat_select")
        if selected_cat != "All":
            filtered_df = filtered_df[filtered_df[c1] == selected_cat]

    # 4. Multi-Select Filter
    if len(cat_cols) > 1:
        c2 = cat_cols[1]
        multi_opts = sorted(df[c2].dropna().unique().tolist())
        selected_multi = st.sidebar.multiselect(
            f"Filter {c2}", multi_opts, default=multi_opts[:5], key="multi_select"
        )
        if selected_multi:
            filtered_df = filtered_df[filtered_df[c2].isin(selected_multi)]

    # 5. Numerical Range Slider
    num_cols = df.select_dtypes(include='number').columns.tolist()
    if num_cols:
        ncol = num_cols[0]
        n_min, n_max = float(df[ncol].min()), float(df[ncol].max())
        val_range = st.sidebar.slider(
            f"Range: {ncol}", n_min, n_max, (n_min, n_max), key="num_slider"
        )
        filtered_df = filtered_df[
            (filtered_df[ncol] >= val_range[0]) & (filtered_df[ncol] <= val_range[1])
        ]

    return filtered_df