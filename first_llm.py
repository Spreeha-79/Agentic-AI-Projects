import ollama
response = ollama.chat(
    model="tinyllama",
    messages=[{"role": "user", "content": "Compose a leave mail."}]
)
print(response['message']['content'])
