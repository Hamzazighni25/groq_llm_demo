from groq import Groq
from dotenv import load_dotenv
import os

# --------------------------------------------
# 🧩 STEP 1 — Load environment variables
# --------------------------------------------
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("❌ Missing GROQ_API_KEY in your .env file!")

# --------------------------------------------
# ⚙️ STEP 2 — Initialize the Groq client
# --------------------------------------------
client = Groq(api_key=api_key)

# --------------------------------------------
# 💬 STEP 3 — Send a prompt
# --------------------------------------------
prompt = input("Enter your prompt: ")

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {"role": "system", "content": "You are a helpful teaching assistant."},
        {"role": "user", "content": prompt}
    ]
)

# --------------------------------------------
# 🤖 STEP 4 — Display the result
# --------------------------------------------
print("\n=== Model Response ===\n")
print(response.choices[0].message.content)
