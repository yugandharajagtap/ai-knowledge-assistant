import streamlit as st
import requests

API = "http://localhost:8000"

st.title("AI Knowledge Assistant")

file = st.file_uploader("Upload Document")

if file:
    res = requests.post(f"{API}/upload", files={"file": file})
    st.success("Uploaded & Processed")

question = st.text_input("Ask Question")

if st.button("Ask"):
    res = requests.post(f"{API}/ask", json={"question": question})
    data = res.json()

    st.write("### Answer")
    st.write(data["answer"])

    st.write("### Sources")
    for s in data["sources"]:
        st.write(s)

