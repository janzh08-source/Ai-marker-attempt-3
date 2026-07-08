import streamlit as st
import google.generativeai as genai

# Setup the AI
api_key = st.secrets["GOOGLE_API_KEY"] # We will set this in Streamlit
genai.configure(api_key=api_key)
model = genai.GenerativeModel('gemini-1.5-flash')

st.title("Edexcel AI Marker")
subject = st.selectbox("Select Subject", ["Maths", "English"])
student_answer = st.text_area("Paste your answer/working out here:")

if st.button("Grade My Work"):
    if student_answer:
        prompt = f"""
        You are an expert Edexcel examiner. Grade the following response:
        Subject: {subject}. 
        Provide a mark, feedback on methodology, and areas for improvement.
        Student Answer: {student_answer}
        """
        response = model.generate_content(prompt)
        st.write("### Feedback:")
        st.write(response.text)
