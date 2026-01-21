import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="HR Analytics Dashboard", layout="wide")
st.title("HR Analytics Dashboard")

df = pd.read_csv("hr_data.csv")

st.sidebar.header("Filter Options")
department = st.sidebar.multiselect(
    "Select Department",
    options=df["Department"].unique(),
    default=df["Department"].unique()
)

filtered_df = df[df["Department"].isin(department)]

col1, col2, col3 = st.columns(3)
col1.metric("Average Satisfaction", round(filtered_df["Satisfaction"].mean(), 2))
col2.metric("Average Salary", f"${int(filtered_df['Salary'].mean()):,}")
col3.metric("Number of Employees", filtered_df.shape[0])

st.divider()

st.subheader("Average Satisfaction by Department")
fig, ax = plt.subplots()
filtered_df.groupby("Department")["Satisfaction"].mean().plot(kind="bar", ax=ax)
ax.set_ylabel("Satisfaction Score")
st.pyplot(fig)

st.subheader("Employee Data")
st.dataframe(filtered_df)

csv = filtered_df.to_csv(index=False)
st.download_button(
    label="Download CSV",
    data=csv,
    file_name="filtered_hr_data.csv",
    mime="text/csv"
)

