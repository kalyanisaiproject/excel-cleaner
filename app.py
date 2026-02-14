import streamlit as st
import pandas as pd

st.set_page_config(page_title="Excel Data Cleaner", layout="centered")

st.title("📊 Excel Data Cleaning Tool")
st.write("Upload your Excel file and download clean data.")

uploaded_file = st.file_uploader("Upload Excel File", type=["xlsx", "csv"])

if uploaded_file:

    # Read file
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)

    st.subheader("Preview Original Data")
    st.dataframe(df.head())

    # Cleaning
    df = df.drop_duplicates()
    df = df.dropna(how="all")
    df = df.apply(lambda x: x.str.strip() if x.dtype == "object" else x)

    # Add Unique ID
    df.insert(0, "Unique_ID", range(1, len(df)+1))

    st.subheader("Preview Cleaned Data")
    st.dataframe(df.head())

    # Download button
    cleaned_file = "cleaned_data.xlsx"
    df.to_excel(cleaned_file, index=False)

    with open(cleaned_file, "rb") as f:
        st.download_button(
            "📥 Download Clean File",
            f,
            file_name="cleaned_data.xlsx"
        )