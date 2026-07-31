from ollama import Client
import time

client = Client()

start = time.time()

response = client.chat(
    model="qwen3:4b",
    messages=[
        {
            "role": "user",
            "content": "Reply only with the word OK"
        }
    ],
    options={
        "temperature": 0,
        "num_predict": 5,
    },
)

print(time.time() - start)
print(response["message"]["content"])
