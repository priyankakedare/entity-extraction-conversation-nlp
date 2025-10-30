# app.py
import streamlit as st
import json
from extractor import extract_entities

st.set_page_config(page_title="Entity Extractor", page_icon="🧠", layout="centered")

# UI Styling
st.markdown("""
    <style>
        .title {
            font-size: 32px;
            font-weight: 700;
            color: #4A4A4A;
            text-align: center;
        }
        .box {
            padding: 15px;
            border-radius: 8px;
            background-color: #F5F7FA;
            border: 1px solid #DCE1E7;
            margin-bottom: 12px;
        }
        .label {
            font-size: 18px;
            font-weight: 600;
            margin-bottom: 10px;
            color: #333333;
        }
    </style>
""", unsafe_allow_html=True)

# Title
st.markdown("<p class='title'>🧠 Conversational Entity Extractor</p>", unsafe_allow_html=True)
st.write("Enter any conversation text below and extract **People**, **Topics**, **Preferences**, and **Facts** automatically.")

# Text Input
text_input = st.text_area("Enter Conversation Text:", height=160, placeholder="Example: My name is Ayesha. I work at Google. I live in Delhi...")

# Extract Button
if st.button("Extract Entities"):
    if text_input.strip():
        result = extract_entities(text_input.strip())

        st.markdown("<div class='label'>🔍 Extracted Entities</div>", unsafe_allow_html=True)
        st.code(json.dumps(result, indent=2), language="json")
    else:
        st.warning("Please enter some text before extracting.")
