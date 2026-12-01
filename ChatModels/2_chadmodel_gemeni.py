from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import os

# source ../venv/Scripts/activate

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash",
    temperature=0.1,
    max_tokens=1000
)
result = llm.invoke("what is capital of pakistan")
print(result.text)