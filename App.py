import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Retail Sales Dashboard", layout="wide")


@st.cache_data
def load_data():
    df = pd.read_csv("data/SampleSuperstore.csv").drop_duplicates()
    df["Profit_Margin"] = (df["Profit"] / df["Sales"]) * 100
    return df


df = load_data()

st.title("Retail Sales & Profit Dashboard")

# فلتر المنطقة في الـ Sidebar
regions = sorted(df["Region"].dropna().unique().tolist())
selected_regions = st.sidebar.multiselect("Select Region", regions, default=regions)

# تطبيق الفلتر
filtered_df = df[df["Region"].isin(selected_regions)]

# KPI Cards
col1, col2, col3 = st.columns(3)
total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
avg_margin = (total_profit / total_sales * 100) if total_sales else 0

col1.metric("Total Sales", f"${total_sales:,.0f}")
col2.metric("Total Profit", f"${total_profit:,.0f}")
col3.metric("Profit Margin", f"{avg_margin:.1f}%")

# رسم تفاعلي داخل Streamlit
reg_summary = (
    filtered_df.groupby("Region", as_index=False)[["Sales", "Profit"]].sum()
)
fig = px.bar(
    reg_summary,
    x="Region",
    y="Sales",
    color="Profit",
    title="Sales & Profit by Region",
    text_auto=".2s",
)
st.plotly_chart(fig, use_container_width=True)

# شارت إضافي: مقارنة المبيعات والأرباح حسب Category
cat_summary = (
    filtered_df.groupby("Category", as_index=False)[["Sales", "Profit"]].sum()
)
fig_cat = px.bar(
    cat_summary,
    x="Category",
    y=["Sales", "Profit"],
    barmode="group",
    title="Sales vs. Profit by Category",
    text_auto=".2s",
)
st.plotly_chart(fig_cat, use_container_width=True)

# Automated Insights ديناميكية حسب الفلاتر
st.subheader("Key Insights")
if not filtered_df.empty:
    top_cat_row = cat_summary.sort_values(by="Sales", ascending=False).iloc[0]
    top_reg_row = reg_summary.sort_values(by="Profit", ascending=False).iloc[0]
    st.write(
        f"- Highest Sales Category: {top_cat_row['Category']} with ${top_cat_row['Sales']:,.0f}."
    )
    st.write(
        f"- Most Profitable Region: {top_reg_row['Region']} with ${top_reg_row['Profit']:,.0f}."
    )
else:
    st.warning("No data matches the selected filters.")

# زر تحميل البيانات بعد الفلترة بصيغة CSV
csv_data = filtered_df.to_csv(index=False).encode("utf-8")
st.download_button(
    label="Download Filtered Data (CSV)",
    data=csv_data,
    file_name="filtered_sales.csv",
    mime="text/csv",
)