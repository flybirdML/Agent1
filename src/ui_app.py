from __future__ import annotations
import os
from pathlib import Path
import streamlit as st
from dotenv import load_dotenv

from agent import FormAgent as _FormAgent


load_dotenv()
st.set_page_config(page_title="Intelligent Form Agent", page_icon="🧠", layout="wide")

st.title("🧠 Intelligent Form Agent")
st.caption(
    "Upload PDFs/DOCX/TXT/CSV/JSON, extract fields, ask questions, and get summaries."
)

with st.sidebar:
    st.header("Settings")
    api_key = st.text_input(
        "Gemini API Key", value=os.getenv("GEMINI_API_KEY", ""), type="password"
    )
    model = st.selectbox(
        "Model", ["gemini-1.5-pro", "gemini-1.5-flash"]
    )  # flash is cheaper
    st.markdown("""Use Flash for speed in demos; switch to Pro for best quality.""")

if api_key:
    agent = _FormAgent(api_key=api_key, model=model)
else:
    st.warning("Enter your Gemini API key to proceed.")
    agent = None

uploaded_files = st.file_uploader(
    "Upload one or more files",
    type=["pdf", "docx", "txt", "csv", "json"],
    accept_multiple_files=True,
)

if uploaded_files and agent:
    st.subheader("Loaded Forms")
    documents = []
    cols = st.columns(2)
    for i, uf in enumerate(uploaded_files):
        bytes_data = uf.getvalue()
        try:
            tmp_dir = st.secrets.get("tmp_dir", ".")
        except Exception:
            tmp_dir = "."
        tmp = Path(tmp_dir) / f"_tmp_{uf.name}"
        tmp.write_bytes(bytes_data)
        doc = agent.load_form(tmp)
        documents.append(doc)
        with cols[i % 2].expander(f"{uf.name}"):
            st.code(doc.text[:2000] + ("..." if len(doc.text) > 2000 else ""))
            st.json({"extracted": doc.extracted.__dict__})

    st.divider()
    st.subheader("Single Form QA")
    c1, c2 = st.columns([3, 1])
    with c1:
        q_single = st.text_input("Question", placeholder="What is the applicant email?")
    with c2:
        idx = st.number_input(
            "Form #", min_value=1, max_value=len(documents), value=1, step=1
        )
    if st.button("Answer Single") and q_single:
        ans = agent.answer_question(q_single, documents[int(idx) - 1])
        st.success(ans)

    st.subheader("Summarize a Form")
    s1, s2 = st.columns([3, 1])
    with s1:
        style = st.selectbox("Style", ["bullet", "paragraph"])
    with s2:
        idx_s = st.number_input(
            "Form # for Summary",
            min_value=1,
            max_value=len(documents),
            value=1,
            step=1,
            key="sumidx",
        )
    if st.button("Summarize"):
        sum_text = agent.summarize_form(documents[int(idx_s) - 1])
        st.info(sum_text)

    st.subheader("Holistic Question Across All Forms")
    q_multi = st.text_input(
        "Cross-form question", placeholder="List all emails across forms"
    )
    if st.button("Answer Across Forms") and q_multi:
        ans2 = agent.holistic_answer(q_multi, documents)
        st.success(ans2)

    st.caption(
        "No data is stored server-side. Temporary files are written locally only."
    )
else:
    st.info("Upload forms to begin.")
