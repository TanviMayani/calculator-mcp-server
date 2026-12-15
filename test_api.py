
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

model = os.getenv("OPENROUTER_MODEL", "openrouter/free")

print("Connecting to OpenRouter...")

try:
    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "user",
                "content": "What is MCP? Explain in one simple sentence."
            }
        ],
        max_tokens=500
    )

    message = response.choices[0].message

    print("\nModel:", response.model)
    print("Finish reason:", response.choices[0].finish_reason)
    print("Content:", repr(message.content))
    print("Tool calls:", message.tool_calls)
    print("Usage:", response.usage)

except Exception as e:
    print("API Error:", str(e))
