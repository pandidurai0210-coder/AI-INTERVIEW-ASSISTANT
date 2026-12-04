import streamlit as st
from groq import Groq
st.set_page_config (page_title = "ai_interview_assist")
st.title("AI INTERVIEW ASSISTANT❤️‍🩹")
st.caption("Created by Pandi Durai")
role = st.selectbox("Job role",["Python developer","Data Analyst","Full stack developer"])
key = st.secrets["GROQ_API_KEY"]
client = Groq(api_key = key)
prompt = "Generate 5 interview questions for the role of" + role
if st.button("Generate response"):
 response = client.chat.completions.create(
   model = "openai/gpt-oss-20b",
   messages = [{"role":"system",
      "content":"You are a 10 years experinced Technical interview"},
    {"role":"user", "content":prompt}],
  temperature = 0.7)
 output = response.choices[0].message.content
 st.write(output)
difficulty = st.selectbox(
    "Select Difficulty",
    ["Beginner", "Intermediate", "Advanced"]
)
prompt = f"""
Role: {role}
Difficulty: {difficulty}

User Input: {user_input}

Generate a response according to the selected role
and difficulty level.
"""
with st.sidebar:

    st.title("User Dashboard")

    with st.expander("👤 Your Profile", expanded=True):
        name = st.text_input("PANDI DURAI B")
        year = st.text_input("3RD")
        college = st.text_input("SIT")
        intro = st.text_area(" am an enthusiastic engineering student interested in AI, Machine Learning, IoT, and software development.
        I enjoy learning new technologies, building innovative projects, and solving real-world problems through technology." 
       )
        

    with st.expander("📁 Project Description", expanded=False):
        project_description = st.text_area(
    "Title:

AI_INTERVIEW ASSISTANT

Explanation:

AI Interview Assistant is an AI-powered application designed to help students prepare for job interviews. It generates interview questions based on the user's profile, skills, and project details. It uses AI models such as OpenAI and Qwen to provide intelligent answers and feedback. It helps users improve their technical knowledge, communication skills, and interview confidence."
        )
     if st.button("Generate Response"):

    with st.spinner("AI is generating your response..."):
        response = generate_response(prompt)

    st.success("Response generated successfully!")
    st.write(response)
     
    model = st.radio(
    "Select AI Model",
    [
        "GPT-4o",
        "GPT-4.1-mini",
        "Qwen"
    ]
)
