import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Retail Analytics", layout="wide")

st.title("🛒 Retail Customer & Sales Intelligence Dashboard")

# ---- Upload CSV ----
uploaded_file = st.file_uploader("📁 Upload your dataset (CSV)", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    # ---- Data Cleaning ----
    df["Customer"] = df["Customer"].str.strip().str.title().str.replace(r"\s+", " ", regex=True)
    df["Domain"] = df["Email"].str.split("@").str[1]

    # ---- Order Processing ----
    df[["Product", "Qty", "Price"]] = df["Order"].str.split("-", expand=True)
    df["Qty"] = df["Qty"].astype(int)
    df["Price"] = df["Price"].astype(int)
    df["Revenue"] = df["Qty"] * df["Price"]

    # ---- Sentiment ----
    df["Sentiment"] = df["Review"].apply(lambda x: "Positive" if "good" in x else "Negative")

    # ---- KPIs ----
    st.subheader("📊 Key Metrics")
    col1, col2, col3 = st.columns(3)

    col1.metric("Total Revenue", f"₹{df['Revenue'].sum()}")
    col2.metric("Total Orders", len(df))
    col3.metric("Avg Revenue", f"₹{int(df['Revenue'].mean())}")

    # ---- Charts ----
    st.subheader("📈 Revenue by Product")
    prod_chart = px.bar(df, x="Product", y="Revenue", color="Product")
    st.plotly_chart(prod_chart, use_container_width=True)

    st.subheader("🌐 Customer Domain Distribution")
    domain_chart = px.pie(df, names="Domain")
    st.plotly_chart(domain_chart, use_container_width=True)

    st.subheader("💬 Sentiment Analysis")
    sentiment_chart = px.histogram(df, x="Sentiment", color="Sentiment")
    st.plotly_chart(sentiment_chart, use_container_width=True)

    # ---- Insights ----
    st.subheader("🧠 Business Insights")

    top_product = df.groupby("Product")["Revenue"].sum().idxmax()

    if df["Revenue"].mean() > 300:
        st.success(f"💰 High revenue trend. Top product: {top_product}")
    else:
        st.warning("📉 Revenue is low. Consider promotions")

    # ---- Data View ----
    st.subheader("📁 Raw Data")
    st.dataframe(df, use_container_width=True)

else:
    st.info("Upload a CSV file to begin 🚀")