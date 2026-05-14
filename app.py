import streamlit as st
import google.generativeai as genai
from pypdf import PdfReader
import os

# --- CONFIGURATION ---
# Replace with your actual Gemini API Key
genai.configure(api_key="YOUR_GEMINI_API_KEY")

def extract_text_from_pdf(pdf_file):
    reader = PdfReader(pdf_file)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text

# --- UI SETUP ---
st.set_page_config(page_title="ForgeReady AI", layout="centered")
st.title("🚀 AI CareerForge: Interview Readiness")
st.write("Get your readiness score and improvement plan in under 2 minutes.")

# Inputs
target_role = st.text_input("Target Job Role (e.g., Software Engineer, Data Analyst)")
intro_text = st.text_area("Your 'Tell me about yourself' pitch (for Communication assessment)")
uploaded_file = st.file_uploader("Upload your Resume (PDF)", type="pdf")

if st.button("Analyze My Readiness"):
    if uploaded_file and target_role and intro_text:
        with st.spinner("Analyzing your profile..."):
            # 1. Extract Resume Text
            resume_content = extract_text_from_pdf(uploaded_file)
            
            # 2. AI Prompt
        model = genai.GenerativeModel('gemini-3-flash-preview')
        prompt = f"""
            You are an elite Technical Recruiter and Career Coach. 
            Evaluate this candidate for the role of: {target_role}
            
            RESUME CONTENT:
            {resume_content}
            
            CANDIDATE INTRO PITCH:
            {intro_text}
            
            ---
            MANDATORY OUTPUT FORMAT:
            
            ### 📊 Interview Readiness Score: [0-100]
            
            #### 🔍 Category Breakdown:
            * **Technical Skills:** [Score/100] - [Justification]
            * **Resume Quality:** [Score/100] - [Justification]
            * **Communication Gaps:** [Score/100] - [Justification]
            * **Portfolio Strength:** [Score/100] - [Justification]
            
            #### 🛠️ Personalized Improvement Plan:
            1. **Immediate Fix:** [Tip]
            2. **Skill Development:** [Tip]
            3. **Communication Tip:** [Tip]
            """

            # --- 3. GET RESULT ---
        response = model.generate_content(prompt)
        st.success("Analysis Complete!")
        st.markdown(response.text)
        
else:
        st.error("Please fill in all fields and upload your resume.")