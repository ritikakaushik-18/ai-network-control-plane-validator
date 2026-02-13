import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def explain_issue(issue_text, config_text):
    response = client.chat.completions.create(
        model="groq/compound",  
        messages=[
            {
                "role": "user",
                "content": f"""
You are a senior network engineer.

Router configuration:
{config_text}

Detected issue:
{issue_text}

Explain the root cause and suggest remediation steps clearly.
"""
            }
        ],
        temperature=0.3
    )

    return response.choices[0].message.content
