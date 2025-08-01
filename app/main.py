
# app/main.py
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st
from model.classifier import classify_question
from model.generator import generate_answer

st.set_page_config(page_title="AI Interview Assistant", layout="centered")
st.title("🤖 AI Interview Question Classifier & Answer Generator")

question = st.text_area("✍️ Enter an interview question:")

if st.button("Generate Answer"):
    if question.strip():
        topic = classify_question(question)
        answer = generate_answer(question)
        st.markdown(f"**🧠 Predicted Topic:** `{topic}`")
        st.markdown("**📌 Generated Answer:**")
        st.success(answer)
    else:
        st.warning("Please enter a question.")
