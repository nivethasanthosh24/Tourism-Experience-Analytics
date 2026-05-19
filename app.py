import streamlit as st
import pandas as pd

st.set_page_config(page_title="Tourism Experience Analytics", layout="wide")

st.title("Tourism Experience Analytics")
st.write("Prediction and Recommendation System for Tourist Attractions")

df = pd.read_csv("cleaned_tourism_data.csv")

st.sidebar.header("User Input")

user_id = st.sidebar.selectbox("Select User ID", df["UserId"].unique())

# Use Attraction if available, otherwise AttractionId
if "Attraction" in df.columns:
    attraction_col = "Attraction"
else:
    attraction_col = "AttractionId"

attraction = st.sidebar.selectbox(
    "Select Attraction",
    df[attraction_col].unique()
)

st.subheader("Dataset Preview")
st.dataframe(df.head())

st.subheader("Tourism Insights")

col1, col2, col3 = st.columns(3)

col1.metric("Total Users", df["UserId"].nunique())
col2.metric("Total Attractions", df[attraction_col].nunique())
col3.metric("Average Rating", round(df["Rating"].mean(), 2))

st.subheader("Top 10 Attractions")

top_attr = df[attraction_col].value_counts().head(10)
st.bar_chart(top_attr)

st.subheader("Visit Mode Distribution")

if "VisitMode_y" in df.columns:
    visit_col = "VisitMode_y"
elif "VisitMode" in df.columns:
    visit_col = "VisitMode"
else:
    visit_col = None

if visit_col:
    st.bar_chart(df[visit_col].value_counts())
else:
    st.warning("VisitMode column not found.")

st.subheader("Recommendation Output")

if st.button("Recommend Attractions"):
    user_data = df[df["UserId"] == user_id]
    recommended = user_data[attraction_col].unique()

    st.write("Attractions already visited by selected user:")
    st.write(recommended)

st.success("Streamlit app running successfully!")