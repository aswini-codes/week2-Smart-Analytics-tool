import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Smart Analytics Tool", layout="wide")

st.title("📊 Smart Analytics Tool")

uploaded_file = st.file_uploader(
    "Upload a CSV File", type=["csv"]
)

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    st.header("📋 Dataset Preview")
    st.dataframe(df.head())

    st.header("📏 Dataset Information")
    st.write("Rows:", df.shape[0])
    st.write("Columns:", df.shape[1])

    st.header("🔍 Missing Value Analysis")
    missing = df.isnull().sum()
    st.dataframe(missing)

    st.header("📈 Statistical Summary")
    st.dataframe(df.describe())

    numeric_cols = df.select_dtypes(include=["int64", "float64"]).columns

    if len(numeric_cols) > 0:

        st.header("📊 Visualization 1: Histogram")

        hist_col = st.selectbox(
            "Select Column for Histogram",
            numeric_cols
        )

        fig1 = px.histogram(
            df,
            x=hist_col,
            title=f"Distribution of {hist_col}"
        )

        st.plotly_chart(fig1, use_container_width=True)

        st.header("📊 Visualization 2: Box Plot")

        box_col = st.selectbox(
            "Select Column for Box Plot",
            numeric_cols,
            key="box"
        )

        fig2 = px.box(
            df,
            y=box_col,
            title=f"Box Plot of {box_col}"
        )

        st.plotly_chart(fig2, use_container_width=True)

        st.header("📊 Visualization 3: Scatter Plot")

        x_col = st.selectbox(
            "Select X Axis",
            numeric_cols,
            key="x"
        )

        y_col = st.selectbox(
            "Select Y Axis",
            numeric_cols,
            key="y"
        )

        fig3 = px.scatter(
            df,
            x=x_col,
            y=y_col,
            title=f"{x_col} vs {y_col}"
        )

        st.plotly_chart(fig3, use_container_width=True)

else:
    st.info("Please upload a CSV file to begin analysis.")