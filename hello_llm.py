import ollama

messages = [
    {"role": "user", "content": "What is a supply chain disruption? One sentence."}
]
response = ollama.chat(model="qwen2.5:7b", messages=messages)
print(response["message"]["content"])
