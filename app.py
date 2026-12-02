import os
import streamlit as st
from google import genai
from dotenv import load_dotenv

load_dotenv()

GEMINI_API = os.getenv("GEMINI_API")
GEMINI_MODEL = os.getenv("GEMINI_MODEL")

st.set_page_config(
    page_title="LLMOPs",
    page_icon=":robot_face:",
    layout="centered"
)

if not GEMINI_API or not GEMINI_MODEL:
    st.error("please set gemibni api and gemini model environment variable in you pc")
    st.stop()
    
    
st.title("AI Support Copilot")
st.caption("Your AI-powered customer support assisstant")

client = genai.Client(api_key=GEMINI_API)

question = st.text_area(
    "Ask a question about your product or service:",
    height=150
)

if st.button("generate Answer"):
    if not question.strip():
        st.warning("please enter a question to generate an answer")
    else:
        with st.spinner("Generating answer..."):
            response = client.models.generate_content(
                model=GEMINI_MODEL,
                contents=question
            )
            answer = response.text
            st.success("Answer generated successfully!")
            st.subheader("Answer:")
            st.write(answer)