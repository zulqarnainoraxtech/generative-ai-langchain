from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

# Initialize the Groq Chat model
llm = ChatGroq(model="openai/gpt-oss-120b")

result = llm.invoke("what is the capital of Pakistan and iran ")
print(result.content)
