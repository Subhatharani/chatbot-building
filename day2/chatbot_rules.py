
from openai import OpenAI

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key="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"
)

user_input = input("Ask a question: ")

messages = [
    {
        "role": "system",
        "content": (
            "You are an IT engineer assistant. "
            "Answer only IT and computer-related content. "
            "If the question is not IT-related, respond with: "
            "'Only IT and computer-related questions are answered. I am an IT engineer.'"
        )
    },
    {
        "role": "user",
        "content": user_input
    }
]

response = client.chat.completions.create(
    model="openai/gpt-4",
    messages=messages,
    temperature=0,
    max_tokens=150
)


print(response.choices[0].message.content)
