from langchain_ollama import ChatOllama

llm = ChatOllama(model="llama3.2")

while True:
    query = input("Candidate: ")

    if query.lower() == "exit":
        break

    response = llm.invoke(query)
    print("\nHR Agent:", response.content)
