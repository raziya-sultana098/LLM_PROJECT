import streamlit as st
from groq import Groq

st.set_page_config(page_title = "myapp_llm" , layout = "centered")
st.sidebar.title("Navigation")

# ================= SIDEBAR UI =================

st.sidebar.title("🤖 AI Interview Assistant")
st.sidebar.caption("Your Personal Interview Preparation Partner")

st.sidebar.divider()

# Welcome section
st.sidebar.subheader("Welcome!")
st.sidebar.write(
    "Prepare smarter and improve your technical interview skills with AI."
)

st.sidebar.divider()

# Profile section
with st.sidebar.expander("👤 My Profile"):
    st.write("**Name:** Raziya Sultana")
    st.write("**USN:** Your USN")
    st.write("**College:** Your College Name")
    st.write("**Department:** AI & ML")
    st.write("**CGPA:** Your CGPA")

# Page information
with st.sidebar.expander("ℹ️ About This Application"):
    st.write("""
    AI Interview Assistant is an AI-powered platform
    that generates technical interview questions and
    answers according to the selected job role and
    difficulty level.
    """)

# Features
with st.sidebar.expander("✨ Key Features"):
    st.write("""
    - Multiple job role selection
    - Three difficulty levels
    - Adjustable question count
    - Multiple AI model options
    - Instant question generation
    - Detailed answers for practice
    """)

# Supported job roles
with st.sidebar.expander("💼 Supported Job Roles"):
    st.write("""
    1. Python Developer
    2. ML Developer
    3. Data Analyst
    4. Software Engineer
    5. Network Engineer
    """)

# Difficulty levels
with st.sidebar.expander("📊 Difficulty Levels"):
    st.write("""
    **Beginner:** Basic concepts and fundamentals.

    **Intermediate:** Practical knowledge and
    technical problem-solving.

    **Advanced:** Complex concepts and
    scenario-based questions.
    """)

# AI model information
with st.sidebar.expander("🧠 AI Models"):
    st.write("""
    **Qwen:** Large language model.

    **GPT-OSS 120B:** Open-weight language model.

    **GPT-OSS 20B:** Smaller open-weight language model.
    """)

# Technology information
with st.sidebar.expander("⚙️ Technologies Used"):
    st.write("""
    - Python
    - Streamlit
    - Groq API
    - Large Language Models (LLMs)
    """)

# How to use
with st.sidebar.expander("📖 How to Use"):
    st.write("""
    1. Select your job role.
    2. Choose difficulty.
    3. Select an AI model.
    4. Set the number of questions.
    5. Click Generate.
    6. Practise the generated answers.
    """)

# Developer information
with st.sidebar.expander("👩‍💻 Developer Information"):
    st.write("**Developed by:** Raziya Sultana")
    st.write("**Department:** AI & ML")
    st.write("**Project:** AI Interview Assistant")

st.sidebar.divider()

st.sidebar.caption("🚀 Powered by Python, Streamlit & Groq")
st.sidebar.caption("Version 1.0 | AI Interview Assistant")




st.title("AI Interview Assistant")
st.caption("Launched by Raziya Sultana")
st.caption("This application will give you Question and answer about interwies")
role = st.selectbox("Job role", ["Python Developer", "ML Developer", "Data Analyst", "Software Engineer", "Network Engineer"])
difficulty = st.selectbox("Difficulty",["Beginner", "Intermediate", "Advanced"])
mymodel = st.selectbox("Model",["qwen/qwen3.8-27b","openai/gpt-oss-120b","openai/gpt-oss-20b"])
num_questions = st.slider("Number of Questions", 1, 10, 5)
key = st.secrets['GROQ_API_KEY']
prompt = "Give " + str(num_questions) + " Frequently asked Interview Questions with Answers for the job role " + role + " with " + difficulty + " difficulty level"
client = Groq(api_key=key)
if st.button("Generate"):
  response = client.chat.completions.create(
    model=mymodel,
    messages=[
        {
            "role": "system",
            "content": "You are an experienced Technical interviwer."
        },
        {
            "role": "user",
            "content": prompt
        }
    ],
    temperature=0.3,
  )
  st.write(response.choices[0].message.content)
st.caption("Powered by Github and Streamlit")



 
