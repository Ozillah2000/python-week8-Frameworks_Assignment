import pandas as pd
import streamlit as st
import os

# Cached loader
@st.cache_data
def load_data():
    try:
        # Try to read the real dataset
        if os.path.exists("data/metadata.csv"):
            df = pd.read_csv("data/metadata.csv")
            
            # If file is empty or has no rows, fallback
            if df.empty:
                raise ValueError("metadata.csv is empty")
            
            return df
        else:
            raise FileNotFoundError("metadata.csv not found")
    
    except Exception as e:
        st.warning(f"⚠️ Could not load metadata.csv ({e}). Using fallback dataset instead.")
        
        # Create a small fallback dataset
        data = {
            "cord_uid": ["abc123", "def456", "ghi789"],
            "title": [
                "Understanding COVID-19",
                "Effects of Social Distancing",
                "Vaccine Development Progress"
            ],
            "authors": ["John Doe", "Jane Smith", "Mike Lee"],
            "journal": ["Medical Journal", "Health Journal", "Science Journal"],
            "publish_time": ["2020-05-10", "2020-06-15", "2021-01-20"]
        }
        return pd.DataFrame(data)

# Main Streamlit app
st.title("📊 CORD-19 Research Insights")
st.write("Exploring COVID-19 research data interactively.")

df = load_data()

# Show basic info
st.subheader("Dataset Preview")
st.write(df.head())

st.subheader("Basic Statistics")
st.write(df.describe(include="all"))

# Example visualization
st.subheader("Publications Over Time")
if "publish_time" in df.columns:
    df["publish_time"] = pd.to_datetime(df["publish_time"], errors="coerce")
    counts = df["publish_time"].dt.year.value_counts().sort_index()
    st.line_chart(counts)
else:
    st.info("No publish_time column available in the dataset.")
