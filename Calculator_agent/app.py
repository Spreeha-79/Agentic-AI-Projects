from langchain_ollama import ChatOllama
from tools import calculator

llm = ChatOllama(model="llama3")

while True:
    query = input("You: ")

    if query.lower() == "exit":
        break

    if any(op in query for op in "+-*/"):
        print("Calculator:", calculator(query))
    else:
        response = llm.invoke(query)
        print("Bot:", response.content)
