from dotenv import load_dotenv
from langchain_groq import ChatGroq
import streamlit as st
from langchain_core.prompts import PromptTemplate, load_prompt

load_dotenv()

st.header("Football Information")

user_prompt = st.text_input('Enter your prompt')
style_input = st.selectbox("Select explaination style", ['begineer friendly','technical','code oriented','mathematical'])
length_input = st.selectbox("Select Output Length", ['short','medium','long'])

templete = load_prompt('templete.json')

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.1, 
    max_tokens=1000
)

if st.button('submit'):
    if user_prompt:
        chain = templete | llm
        result = chain.invoke({
            "user_prompt": user_prompt,
            "style_input": style_input,
            "length_input": length_input
        })
        st.write(result.content)
    else:
        st.warning("Please enter a prompt first.")