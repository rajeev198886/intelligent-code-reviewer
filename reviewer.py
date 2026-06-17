import os
from groq import Groq
from dotenv import load_dotenv

# Load .env file
load_dotenv()

# Check API key
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError(
        "GROQ_API_KEY not found. Check your .env file."
    )

# Create Groq Client
client = Groq(api_key=api_key)


def review_code(code):

    system_prompt = """
You are a Senior Software Engineer.

Analyze the code and provide output in EXACT format:

# Bug Report
- List all bugs
- Security issues
- Performance issues

# Plain English Explanation
Explain the code in simple language.

# Optimized Code
Provide improved code inside a markdown code block.
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": code
            }
        ],
        temperature=0.2,
        max_tokens=1000
    )

    return response.choices[0].message.content