from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

# Initialize the Groq Chat model
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.1, 
    max_tokens=600
)

result = llm.invoke("write poem on football")
print(result.content)
