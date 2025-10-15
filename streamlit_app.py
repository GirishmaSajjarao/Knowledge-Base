# streamlit_app.py
import streamlit as st
import requests

API_BASE = st.sidebar.text_input("API base url", value="http://localhost:8000")

st.title("Knowledge-base Search Engine — Demo")

st.header("Ingest documents")
uploaded = st.file_uploader("Upload PDF or text files", accept_multiple_files=True)
if st.button("Upload to KB"):
    if not uploaded:
        st.warning("Please select at least one file")
    else:
        with st.spinner("Uploading..."):
            multipart = []
            for f in uploaded:
                multipart.append(("files", (f.name, f.getvalue(), f.type)))
            resp = requests.post(f"{API_BASE}/ingest", files=multipart)
            if resp.ok:
                st.success(resp.json().get("message"))
            else:
                st.error(f"Error: {resp.status_code} {resp.text}")

st.header("Ask a question")
query = st.text_input("Your question")
if st.button("Ask"):
    if not query:
        st.warning("Type a question")
    else:
        with st.spinner("Searching..."):
            resp = requests.post(f"{API_BASE}/query", params={"q": query})
            if resp.ok:
                data = resp.json()
                st.subheader("Answer")
                st.write(data.get("answer"))
                st.subheader("Sources")
                st.json(data.get("sources"))
            else:
                st.error(f"Error: {resp.status_code} {resp.text}")
