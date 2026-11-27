# 🚀 Groq LLM Demo

This hands-on exercise shows how to safely call a Large Language Model (LLM) using the **Groq API** and how to manage your API key using a `.env` file.

---

## 🧩 What You'll Learn
- How to store API keys securely with a `.env` file
- How to use `python-dotenv` to load environment variables
- How to connect to **openai/gpt-oss-20b** using Groq's fast API

---

## ⚙️ Setup Instructions

### 1️⃣ Create a Groq Account
1. Go to [https://console.groq.com/keys](https://console.groq.com/keys)
2. Sign in with Google or GitHub
3. Copy your **API key**

---

### 2️⃣ Open This Folder in VS Code
If you received a ZIP:
1. Unzip it.
2. Open it in **VS Code**.

---

### 3️⃣ Create a Virtual Environment
```bash
python -m venv venv
source venv/bin/activate      # Mac/Linux
venv\Scripts\activate         # Windows
```

---

### 4️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

---

### 5️⃣ Create a .env File

In the project root, create a new file named `.env` and add:

```
GROQ_API_KEY=YOUR_GROQ_API_KEY_HERE
```

---

### 6️⃣ Run the Script
```bash
python main.py
```

Then type:

```
Explain attention mechanisms like I'm five.
```

---

## 💡 Why Use .env Files?

✅ Keeps your API keys secret  
✅ Makes collaboration safer  
✅ Prevents accidentally pushing keys to GitHub  
✅ Works across environments (Windows, macOS, Linux)

---

## 🚀 Optional Experiments

**Try adding multiple keys:**

```
OPENROUTER_API_KEY=...
AZURE_API_KEY=...
```

Then use `os.getenv()` in your scripts.

**Change the model** (in `main.py`):

```python
model="openai/gpt-oss-20b"   # default
# Other options: "openai/gpt-oss-120b", "qwen/qwen3.8-27b", "allam-2-7b"
```

---

## ⚠️ Notes

- Never upload `.env` files publicly.
- `.gitignore` is included so Git skips `.env`.
- Groq API is free but may have rate limits.

---

**Made for:** "Understanding Large Language Models (LLMs)" Workshop  
**Facilitators:** DeepFlow ESPRIT-Nour Jazi & Roua Khalfet