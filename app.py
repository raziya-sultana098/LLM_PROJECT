import streamlit as st
from groq import Groq

st.set_page_config(page_title = "myapp_llm" , layout = "centered")
st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select a page",
    ["Profile", "Page Info"]
)
if page == "Profile":

    st.title("Student Profile")

    st.write("**Name:** Raziya Sultana")
    st.write("**USN:** Enter your USN")
    st.write("**College:** Enter your college name")
    st.write("**Department:** AI & ML")
    st.write("**CGPA:** Enter your CGPA")
elif page == "Page Info":

    st.title("About AI Interview Assistant")

    st.write("""
    AI Interview Assistant is an AI-powered web application
    developed using Python and Streamlit.

    **Features:**
    - Select your job role.
    - Choose interview difficulty.
    - Select an AI model.
    - Choose the number of questions.
    - Generate interview questions with answers.

    **Technology Used:**
    - Python
    - Streamlit
    - Groq API
    - Large Language Models
    """)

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



 
