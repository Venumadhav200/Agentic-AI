from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def search_internet(query, history=None):

    if history is None:
        history = []

    messages = [
        {
            "role": "system",
            "content": """
You are a helpful conversational AI assistant.

Answer the user's question clearly and accurately.

Use the previous conversation to understand context
and follow-up questions.

Do not invent facts.

You do not have live internet access.

If the user asks for current or real-time information,
clearly explain that live web search is not currently available.

Do not mention internal agents or routing.
"""
        }
    ]

    messages.extend(history)

    messages.append(
        {
            "role": "user",
            "content": query
        }
    )

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=messages,
        temperature=0.3,
        max_tokens=1000
    )

    return {
        "answer": response.choices[0].message.content
    }