import streamlit as st

def apply_filters(df):
    st.sidebar.markdown("## 🎛️ Filters")
    st.sidebar.markdown("---")

    st.sidebar.markdown("**Origin**")
    origins = st.sidebar.multiselect(
        "Select origins",
        options=sorted(df["origin"].unique()),
        default=sorted(df["origin"].unique()),
        label_visibility="collapsed"
    )

    st.sidebar.markdown("**Cylinders**")
    all_cyls = sorted(df["cylinders"].unique().tolist())
    cyls = st.sidebar.multiselect(
        "Select cylinders",
        options=all_cyls,
        default=all_cyls,
        label_visibility="collapsed"
    )

    st.sidebar.markdown("**Model Year**")
    year_range = st.sidebar.slider(
        "Year range",
        int(df["model_year"].min()),
        int(df["model_year"].max()),
        (int(df["model_year"].min()), int(df["model_year"].max())),
        label_visibility="collapsed"
    )

    st.sidebar.markdown("**MPG Range**")
    mpg_range = st.sidebar.slider(
        "MPG range",
        float(df["mpg"].min()),
        float(df["mpg"].max()),
        (float(df["mpg"].min()), float(df["mpg"].max())),
        label_visibility="collapsed"
    )

    st.sidebar.markdown("---")
    filtered = df[
        (df["origin"].isin(origins)) &
        (df["cylinders"].isin(cyls)) &
        (df["model_year"] >= year_range[0]) &
        (df["model_year"] <= year_range[1]) &
        (df["mpg"] >= mpg_range[0]) &
        (df["mpg"] <= mpg_range[1])
    ]

    st.sidebar.metric("Filtered Cars", len(filtered), f"{len(filtered)-len(df)} from total")
    return filtered
