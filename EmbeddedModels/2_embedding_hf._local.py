from langchain_huggingface import HuggingFaceEmbeddings
from dotenv import load_dotenv

load_dotenv()

embedding = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2",
    # output_dimensionality=200
)
text = "i am zulqarnain"
result =  embedding.aembed_query(text)
print(result)