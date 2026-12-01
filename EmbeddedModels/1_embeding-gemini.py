from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv
load_dotenv()
embeddings = GoogleGenerativeAIEmbeddings(
    model="gemini-embedding-001",
    output_dimensionality=20
)
document = [
    "i am zulqarnain",
    "i am 24 years old",
    "i am a software engineer"
]
result = embeddings.embed_documents(document)
print(result)
print("Vector dimensions:", len(result))