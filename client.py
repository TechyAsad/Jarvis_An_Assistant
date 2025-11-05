import ollama

response = ollama.chat(
        model='llama3',
        messages=[
            {'role': 'system', 'content': 'You are Jarvis, a helpful AI assistant.'},
            {'role': 'user', 'content': "what is coding"}
        ]
    )

print(response['message']['content'])


