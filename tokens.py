import os
from dotenv import load_dotenv
from groq import Groq

# Load environment variables
load_dotenv()

# Get API key
my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("GROQ_API_KEY not found in .env file.")

# Create Groq client
client = Groq(api_key=my_api_key)

model = "llama-3.3-70b-versatile"

# -------------------------------
# Part 1: Token Usage
# -------------------------------

prompts = [
    "Hi",
    "Explain time travelling in detail",
    "Write a 1000-word essay on deep learning"
]

print("=" * 60)
print("TOKEN USAGE")
print("=" * 60)

for prompt in prompts:
    messages = [
        {
            "role": "user",
            "content": prompt
        }
    ]

    response = client.chat.completions.create(
        model=model,
        messages=messages
    )

    usage = response.usage

    print(f"\nPrompt: {prompt}")
    print(f"Prompt Tokens     : {usage.prompt_tokens}")
    print(f"Completion Tokens : {usage.completion_tokens}")
    print(f"Total Tokens      : {usage.total_tokens}")

# -------------------------------
# Part 2: System Prompt
# -------------------------------

print("\n" + "=" * 60)
print("SYSTEM PROMPT EXAMPLE")
print("=" * 60)

messages = [
    {
        "role": "system",
        "content": "You are a strict office colleague and my manager."
    },
    {
        "role": "user",
        "content": "I love you."
    }
]

response = client.chat.completions.create(
    model=model,
    messages=messages
)

print("\nAssistant Response:\n")
print(response.choices[0].message.content)