from openai import OpenAI

APIKey = "sk-aefdf377cfd8499683864456be9e8217"
APIUrl = "https://api.deepseek.com"
AIModel = "deepseek-chat"

client = OpenAI(api_key=APIKey, base_url=APIUrl)

response = client.chat.completions.create(
    model=AIModel,
    messages=[
        {"role": "system", "content": "You are a helpful assistant"},
        {"role": "user", "content": "Hello"},
    ],
    stream=False
)

print(response.choices[0].message.content)
