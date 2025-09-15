import streamlit as st

st.title("🎈 My new app")
st.write(
    "Let's start building! For help and inspiration, head over to [docs.streamlit.io](https://docs.streamlit.io/)."
)
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Option Trading Tool", layout="wide")
st.title("📊 Option Trading Tool")

# Upload CSV or use sample data
uploaded_file = st.file_uploader("Upload Option Data CSV", type=["csv"])
if uploaded_file:
    df = pd.read_csv(uploaded_file)
else:
    st.info("Using sample data (sample_data.csv)")
    df = pd.read_csv("sample_data.csv")

# Show data
st.subheader("Option Data")
st.dataframe(df)

# Calculate OI difference
df['OI_Diff'] = df['CE_OI'] - df['PE_OI']

# OI Diff chart
st.subheader("OI Difference (CE - PE)")
st.line_chart(df[['OI_Diff']])

# CE vs PE OI bar chart
st.subheader("CE vs PE OI")
fig = px.bar(df, x=df.index, y=['CE_OI', 'PE_OI'], barmode='group')
st.plotly_chart(fig, use_container_width=True)

# CE vs PE IV chart
st.subheader("CE vs PE IV")
fig2 = px.line(df, x=df.index, y=['CE_IV', 'PE_IV'])
st.plotly_chart(fig2, use_container_width=True)

# Spot price movement
st.subheader("Spot Price Movement")
fig3 = px.line(df, x=df.index, y='Spot')
st.plotly_chart(fig3, use_container_width=True)

st.success("✅ Option Trading Tool is ready! Upload your data or use sample_data.csv")
