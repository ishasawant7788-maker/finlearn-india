import streamlit as st
from core.quiz_loader import load_quiz

st.set_page_config(
    page_title="FinLearn India Quiz",
    page_icon="📝"
)

quiz = load_quiz("quizzes/inflation_quiz.yaml")

st.title(quiz["title"])
st.caption("Test your understanding!")

questions = quiz["questions"] #Extracts the list of questions from our quiz dictionary.

# Remember whether the quiz has been submitted
if "quiz_submitted" not in st.session_state:
    st.session_state["quiz_submitted"] = False

score = 0

# Display questions
for question in questions: #A loop. It goes through every question in the list, one at a time.


    st.subheader(question["question"]) #Displays the question as a heading.

    selected_option = st.radio( #Creates selectable options where the user can choose one answer.
        "Choose your answer:",
        question["options"],
        index=None,
        key=question["id"], #Gives each question a unique identifier in Streamlit.
        disabled=st.session_state["quiz_submitted"] 
    )

    # Display feedback only after submission
    if st.session_state["quiz_submitted"]:

        correct_option = question["options"][question["correct_answer"]]

        if selected_option == correct_option:

            st.success("Correct answer!")
            score += 1

        else:

            st.error("Incorrect answer!")
            st.write(f"Correct answer: {correct_option}")

        st.info(question["explanation"])

    st.divider()


# Submit button
if not st.session_state["quiz_submitted"]:

    if st.button("Submit answers"):

        st.session_state["quiz_submitted"] = True
        st.rerun()


# Display final scoreboard
else:

    total_questions = len(questions)
    percentage = (score / total_questions) * 100

    st.subheader("Your Quiz Results")

    st.write(f"Your score: {score}/{total_questions}")
    st.write(f"Percentage: {percentage:.1f}%")


