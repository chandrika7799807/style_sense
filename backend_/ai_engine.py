import os
from dotenv import load_dotenv
from groq import Groq

# Load .env file from the backend directory
load_dotenv(os.path.join(os.path.dirname(__file__), '.env'))

# Ensure the GROQ_API_KEY is set (either in environment or in a .env file)
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
if not GROQ_API_KEY:
    raise RuntimeError(
        "GROQ_API_KEY is not set. Set the environment variable `GROQ_API_KEY` "
        "or create a `.env` file in the backend folder with `GROQ_API_KEY=your_key`."
    )

client = Groq(api_key=GROQ_API_KEY)

def generate_outfit(data):
    prompt = "Generate a stylish outfit for a party"

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7,
        max_tokens=200
    )

    return {"outfit": response.choices[0].message.content}
