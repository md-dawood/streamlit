import streamlit as st
import pandas as pd

st.set_page_config(page_title="Student Dashboard", layout="wide")

st.title("🎓 Student Management Dashboard")

# Load CSV
df = pd.read_csv(r"C:\Users\Dell\Downloads\student_performance.csv")

st.subheader("Student Data")
st.dataframe(df, use_container_width=True)

# Statistics
st.subheader("Student Statistics")

col1, col2, col3 = st.columns(3)

col1.metric("Total Students", len(df))
col2.metric("Average Marks", round(df["Marks"].mean(), 2))
col3.metric("Highest Marks", df["Marks"].max())

# Department Filter
st.subheader("Department Filter")

dept = st.selectbox("Select Department", ["All"] + list(df["Department"].unique()))

if dept == "All":
    filtered_df = df
else:
    filtered_df = df[df["Department"] == dept]

st.dataframe(filtered_df, use_container_width=True)

# Search Student
st.subheader("Search Student")

name = st.text_input("Enter Student Name")

if name:
    result = df[df["Name"].str.contains(name, case=False, na=False)]
    st.dataframe(result)

# Student Details
st.subheader("Student Details")

student = st.selectbox("Choose Student", df["Name"].unique())

details = df[df["Name"] == student]

st.json(details.iloc[0].to_dict())