import streamlit as st

st.title("Query Param Test")

st.write("Current query params:", st.query_params)

if st.button("Set Page to Resume"):
    st.query_params["page"] = "resume"

if st.button("Clear"):
    st.query_params.clear()
