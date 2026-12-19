import streamlit as st
from groq import Groq

st.set_page_config(page_title = "myapp_llm" , layout = "centered")
st.sidebar.title("Navigation")

st.sidebar.title("Menu")

with st.sidebar.expander("Profile"):
    st.write("Name: Raziya Sultana")
    st.write("USN: Your USN")
    st.write("College: Your College")
    st.write("Department: AI & ML")
    st.write("CGPA: Your CGPA")

with st.sidebar.expander("Page Info"):
    st.write("AI Interview Assistant")
    st.write("This application generates technical interview questions and answers using AI.")
    st.write("Technology Used:")
    st.write("- Python")
    st.write("- Streamlit")
    st.write("- Groq API")
    st.write("- LLM")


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



 
