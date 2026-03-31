import streamlit as st
import requests

st.title("Argo SQL Agent")

query = st.text_input("Enter your question:")
if st.button("Run Query"):
    if query.strip() != "":
        resp = requests.post("http://127.0.0.1:8000/ask", json={"query": query})
        data = resp.json()
        st.subheader("Generated SQL")
        st.code(data["sql_used"])
        st.subheader("Results")
        if data["results"]:
            st.dataframe(data["results"])
        else:
            st.write("No results returned.")
