from openai import OpenAI

client = OpenAI()

response = client.responses.create(
    model="gpt-6.2-astra",
    input="Reply with: Northstar support agent API connection works.",
)

print(response.output_text)