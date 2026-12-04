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
            "SELF INTRODUCTION",
            placeholder="Hello, my name is PANDIDURAI.B I am currently pursuing my B.Tech in Artificial Intelligence and Data Science at Sethu Institute of Technology. I am interested in software development and artificial intelligence."
        )
    with st.expander("📁 My Project Details", expanded=False):
          st.write("Title:AI_INTERVIEW_ASSISTANT")
st.write("Explanation:AI Interview Assistant is an AI-powered application designed to help students prepare for job interviews. It generates interview questions based on the selected job role and difficulty level. It uses AI models such as OpenAI and Qwen to generate intelligent interview questions. It helps students improve their technical knowledge, communication skills and interview confidence.")

        technologies = st.text_input(
            "Technologies Used",
            placeholder="Python, AI, ML, Streamlit..."
        )

        key_features = st.text_area(
            "Key Features",
            placeholder="Enter your project features..."
        )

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
    You are an intelligent AI Interview Assistant.

    Automatically generate interview preparation content
    without requiring an interview topic.

    Generate:
    1. Interview tips and communication skills.
    2. Five common fresher interview questions.
    3. Five technical interview questions with answers.
    4. Five HR interview questions with answers.
    5. Professional sample answers.

    Make the content suitable for college students and freshers.
    """

    with st.spinner(f"Generating using {model}..."):
        try:
            response = generate_response(prompt, model)
            st.success("AI Interview Preparation Generated!")
            st.markdown(response)

        except Exception as e:
            st.error(f"Error generating response: {e}")

