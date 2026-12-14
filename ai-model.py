import requests


# AI-modelintegration en model-control



payload = {
    'model': 'qwen3:0.6b',
    'messages': [
        {
            'role': 'system',  # System Prompt = General behavioral instructions. A system prompt guides model behavior, but it does not guarantee that the model will always follow the instructions correctly.
            'content': 'You are an AI engineer and instructor. Explain technical topics in no more than three sentences, using correct Dutch.'
        },
        {
            'role': 'user',
            'content': 'What is a Large Language Model?'
        }
    ],
    'stream': False
}



request = requests.post(
    "http://localhost:11434/api/chat",
    json=payload
)

response = request.json()

print(response['message']['content'])
