import streamlit as st
from groq import Groq
st.set_page_config (page_title = "ai_interview_assist")
st.title("❤️‍🩹AI INTERVIEW ASSISTANT❤️‍🩹")
st.caption("Created by Pandi Durai")
role = st.selectbox("Job role",["Python developer","Data Analyst","Full stack developer","Java developer","Machine learning engineer"])
key = st.secrets["GROQ_API_KEY"]
client = Groq(api_key = key)
prompt = "Generate 5 interview questions for the role of" + role

difficulty = st.selectbox(
    "Select Difficulty",
    ["Beginner", "Intermediate", "Advanced"]
)
prompt = f"""
Role: {role}
Difficulty: {difficulty}

Generate a response according to the selected role
and difficulty level.
"""
import os

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_response(prompt, model):

    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.7
    )

    return response.choices[0].message.content
with st.sidebar:

    st.title("👤 My Profile")

    with st.expander("Personal Information", expanded=True):
        st.write("NAME:PANDI DURAI B")
        st.write("AGE:22") 
        st.write("YEAR:3RD")
        st.write("COLLEGE:SIT")
        intro = st.text_area(
            "SELF INTRODUCTION:",
            placeholder="Hello, my name is PANDIDURAI.B I am currently pursuing my B.Tech in Artificial Intelligence and Data Science at Sethu Institute of Technology. I am interested in software development and artificial intelligence."
        )
    with st.expander("📁 My Project Details", expanded=False):
          st.write("Title:AI_INTERVIEW_ASSISTANT")
          st.write("Explanation:AI Interview Assistant is an AI-powered application designed to help students prepare for job interviews. It generates interview questions based on the selected job role and difficulty level. It uses AI models such as OpenAI and Qwen to generate intelligent interview questions. It helps students improve their technical knowledge, communication skills and interview confidence.")

st.subheader("Select AI Model")

model = st.selectbox(
    "Choose your AI Model",
    [
        "openai/gpt-oss-20b",
        "openai/gpt-oss-120b",
        "qwen/qwen3.8-27b"
    ]
)
if st.button("Generate Response"):
    prompt = """
   You are an intelligent AI Interview Expert.

    Independently think and identify the FIVE most important
    interview questions that candidates should prepare for.

    Requirements:

    1. Select exactly FIVE questions.
    2. Think independently and select questions based on
       interview importance and usefulness.
    3. Do not use a fixed predefined question list.
    4. Generate different questions on each request.
    5. Include a professional sample answer for every question.
    6. Include a short explanation of why each question matters.
    7. Choose a suitable mixture of HR, technical,
       problem-solving and career-related questions.
    8. Make questions suitable for students and freshers.
    9. Avoid repeating questions within the same response.
    10. Use clear and professional language.
    11.   Job Role: {job_role}
          Difficulty Level: {difficulty}
            Requirement: {requirement}

            Automatically choose the most suitable
            programming language for this job role.

            Generate a complete working program with:
            1. Programming language
            2. Complete source code
            3. Sample input and output
            4. Brief explanation
    Output format:

    QUESTION 1:
    Question:
    Sample Answer:
    Why It Is Important:

    Continue until QUESTION 5.

    Select the questions yourself. Do not ask the user for a topic.
    """

    with st.spinner(f"{model} is thinking..."):
        try:
            response = generate_response(prompt, model)

            st.success("Five Important Questions Generated!")
            st.markdown(response)

        except Exception as e:
            st.error(f"Error generating questions: {e}")

