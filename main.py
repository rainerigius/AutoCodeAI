from openai import OpenAI

APIKey = "sk-aefdf377cfd8499683864456be9e8217"
APIUrl = "https://api.deepseek.com"
AIModel = "deepseek-chat"

def DeepseekAPI(input, instructions, api_key = APIKey, base_url = APIUrl, model = AIModel):
    client = OpenAI(api_key = api_key, base_url = base_url)
    response = client.chat.completions.create(
        model = model,
        messages=[
            {"role": "system", "content": instructions},
            {"role": "user", "content": input},
        ],
        stream=False
    )
    APIResponse = response.choices[0].message.content
    return APIResponse


if __name__ == "__main__":
    #userinput = input("Input idea: ")
    print(DeepseekAPI("ciao", ""))