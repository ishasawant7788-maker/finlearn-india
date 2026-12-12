import streamlit as st
from core.loader import get_lesson_list, load_lesson

st.set_page_config(
    page_title="FinLearn India",
    page_icon="📘"
)

st.title("FinLearn India")
st.caption("Financial Foundations")

lessons = get_lesson_list("content/foundations")   #Finds all lessons

if lessons:
    lesson_titles = [lesson["title"] for lesson in lessons] #extract titles

    selected_title = st.sidebar.selectbox(    #creates a dropdown
        "Choose a lesson",
        lesson_titles
    )

    selected_lesson = next(   #finds the selected lesson matching the selected title
        lesson for lesson in lessons
        if lesson["title"] == selected_title
    )

    metadata, content = load_lesson(selected_lesson["path"])  #loads the selected markdown file and displays it

    st.markdown(content)

else:
    st.warning("No lessons found.")
