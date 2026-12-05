
import streamlit as st
from core.loader import load_lesson

metadata, content = load_lesson("content/foundations/inflation.md")

st.set_page_config(
    page_title=metadata["title"],
    page_icon="📘"
)

st.caption("FinLearn India | Financial Foundations")

st.markdown(content)
