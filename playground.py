import streamlit as st

st.title("Streamlit Playground")

st.header("Counter 1: Normal Python Variable")

count = 0

if st.button("Increase normal counter"):
    count = count + 1

st.write("Normal counter:", count)


st.header("Counter 2: Session State")

if "session_count" not in st.session_state:
    st.session_state.session_count = 0   #First, check whether session_count already exists in Streamlit's session memory. 
                                          #If it doesn't exist, initialise it to 0.
                                          #If it already exists, don't reset it.

if st.button("Increase session counter"):
    st.session_state.session_count += 1   #This increases the stored value by one.

st.write("Session counter:", st.session_state.session_count)

if st.button("Reset session counter"):
    st.session_state.session_count = 0