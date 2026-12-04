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

      
        name = st.text_input("Your Name")
        year = st.text_input("Year of Study")
        college = st.text_input("College Name")

        intro = st.text_area(
            "Self Introduction",
            placeholder="Write your own self introduction..."
        )
    with st.expander("📁 My Project Details", expanded=False):

        project_title = st.text_input("Project Title")

        project_description = st.text_area(
            "Project Description",
            placeholder="Explain your actual project..."
        )


        technologies = st.text_input(
            "Technologies Used",
            placeholder="Python, AI, ML, Streamlit..."
        )

        key_features = st.text_area(
            "Key Features",
            placeholder="Enter your project features..."
        )
st.subheader("AI MODEL 🤖")

ai_model = st.radio(
    "Select AI Model",
    [
        "openai/gpt-oss-20b",
        "openai/gpt-oss-120b",
        "qwen/qwen3.8-27b"
    ],
    horizontal=True
)
if st.button("Generate Response"):
    prompt = """
    Act as an expert AI Interview Assistant.

    Automatically generate interview preparation content.

    Include:
    1. Five HR interview questions with answers.
    2. Five technical interview questions with answers.
    3. Common fresher interview questions.
    4. Communication and confidence tips.
    5. Important interview preparation tips.

    Do not ask the user to enter an interview topic.
    Generate content automatically for freshers.
    """

    model = "gemini-2.5-flash"

    with st.spinner("AI is generating interview questions..."):
        try:
            response = generate_response(prompt, model)
            st.success("Interview preparation generated!")
            st.markdown(response)

        except Exception as e:
            st.error(f"Error generating response: {e}")

        except Exception as e:
            st.error(f"Error generating response: {e}")

