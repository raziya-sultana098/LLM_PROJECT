import streamlit as st
from groq import Groq

st.set_page_config(page_title = "myapp_llm" , layout = "centered")
st.sidebar.title("Navigation")

# Sidebar Menu
st.sidebar.title("🤖 AI Interview Assistant")
st.sidebar.caption("Welcome to My Application")
st.sidebar.divider()

# Profile
with st.sidebar.expander("👤 Profile"):

    st.subheader("Personal Details")
    st.write("**Name:** Raziya Sultana")
    st.write("**College:** Your College Name")
    st.write("**USN:** Your USN")
    st.write("**Department:** AI & ML")
    st.write("**Semester:** 5th Semester")
    st.write("**Location:** Tumkur, Karnataka")

    st.divider()

    st.subheader("Academic Details")
    st.write("**Degree:** B.E.")
    st.write("**Specialization:** Artificial Intelligence & Machine Learning")
    st.write("**CGPA:** Your CGPA")

    st.divider()

    st.subheader("Technical Skills")
    st.write("""
    - Python
    - C Programming
    - Machine Learning
    - Generative AI
    - Prompt Engineering
    - AI Automation
    - Web Development
    - Data Structures and Algorithms
    """)

    st.divider()

    st.subheader("Certifications")
    st.write("""
    - Introduction to Python – Mavi Technologies
    - Generative AI – Udemy
    - AI Automation – Udemy
    - Python Libraries with Machine Learning – Udemy
    - DSA – Simplilearn
    """)

    st.divider()

    st.subheader("Achievements")
    st.write("""
    - Winner of IEEE Student Branch Coding Challenge
    """)

    st.divider()

    st.subheader("Career Interests")
    st.write("""
    - AI & Machine Learning
    - Cloud Computing
    - DevOps
    - Software Development
    """)


# Page Information
with st.sidebar.expander("ℹ️ Page Info"):

    st.subheader("About the Application")
    st.write("""
    AI Interview Assistant is an AI-powered application
    developed to help students and job seekers prepare
    for technical interviews.
    """)

    st.divider()

    st.subheader("Purpose")
    st.write("""
    - Improve interview preparation.
    - Practise technical questions.
    - Improve technical knowledge.
    - Build interview confidence.
    """)

    st.divider()

    st.subheader("Application Features")
    st.write("""
    - AI-generated interview questions.
    - Detailed answers.
    - Multiple job roles.
    - Different difficulty levels.
    - Adjustable question count.
    - Multiple AI models.
    """)

    st.divider()

    st.subheader("Technologies Used")
    st.write("""
    - Python
    - Streamlit
    - Groq API
    - Large Language Models (LLMs)
    """)

    st.divider()

    st.subheader("How It Works")
    st.write("""
    The application accepts user preferences
    and sends a prompt to an AI model through
    the Groq API. The generated interview
    questions and answers are displayed
    in the application.
    """)

    st.divider()

    st.subheader("Developer")
    st.write("Developed by Raziya Sultana")

st.sidebar.divider()
st.sidebar.caption("Powered by Python | Streamlit | Groq")
st.sidebar.caption("Version 1.0")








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



 
