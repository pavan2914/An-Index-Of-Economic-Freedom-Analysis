import streamlit as st
import pandas as pd

st.title("Economic Freedom Analysis")
df = pd.read_csv('data/economic_freedom.csv')
top10 = df.sort_values(by='Score', ascending=False).head(10)
st.bar_chart(top10.set_index('Country')['Score'])
