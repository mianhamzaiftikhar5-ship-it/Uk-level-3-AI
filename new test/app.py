import streamlit as st
import google.generativeai as genai

# Aapki API Key yahan set hai
genai.configure(api_key="AIzaSyB4U3IVWeV-SaXosvtgW7A4QnHgBv_73uM")
model = genai.GenerativeModel('gemini-pro')

st.set_page_config(page_title="AI Registration", page_icon="🎓")

st.title("🎓 AI Student Registration")
st.write("Salam! Neeche apni details likhein.")

# Form shuru
with st.form("my_form"):
    name = st.text_input("Aapka Naam:")
    roll_no = st.text_input("Aapka Roll Number:")
    submit = st.form_submit_button("Register Karein")

if submit:
    if name and roll_no:
        prompt = f"Student {name} with roll no {roll_no} registered. Give a short, very friendly welcome in Roman Urdu."
        response = model.generate_content(prompt)
        st.success(response.text)
        st.balloons()
    else:
        st.error("Bhai, dono cheezein likhna zaroori hain!")
