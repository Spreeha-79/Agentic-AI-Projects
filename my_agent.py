import ollama
# Send a message to TinyLlama
response = ollama.chat(
    model='tinyllama',
    messages=[
        {'role': 'user', 'content': 'Say hello in 10 words or less'},
        {'role': 'user', 'content': 'Who are you?'}
    ]
)
# Print only the text part of the response
print(response['message']['content'])
