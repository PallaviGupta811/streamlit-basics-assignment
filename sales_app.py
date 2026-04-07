import streamlit as st
import pandas as pd

# title
st.title("Sales Dashboard")
st.subheader("Simple app to view product sales by category")

# data
data = {
    "Product": ["Laptop", "Shirt", "Phone", "Jeans", "Tablet"],
    "Category": ["Electronics", "Clothing", "Electronics", "Clothing", "Electronics"],
    "Sales": [5000, 1500, 3000, 2000, 2500]
}

df = pd.DataFrame(data)

# sidebar filter
category = st.sidebar.selectbox("Select Category", df["Category"].unique())

# filter data
filtered_df = df[df["Category"] == category]

# display
st.write("Showing data for:", category)
st.dataframe(filtered_df)

# chart (FIXED)
st.line_chart(filtered_df.set_index("Product")["Sales"])
