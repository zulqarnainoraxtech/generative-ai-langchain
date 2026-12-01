from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.messages import SystemMessage,HumanMessage,AIMessage
load_dotenv()

model = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.1, 
    max_tokens=200
)

chat_history = [
    SystemMessage(content="you are a helpful AI assistant")
]

while True:
    user_input = input('you: ')
    chat_history.append(HumanMessage(content=user_input))
 
    if user_input == 'exit':
        break
    result = model.invoke(chat_history)

    chat_history.append(AIMessage(content=result.content))
    print("AI: ", result.content)
    
print(chat_history)    
