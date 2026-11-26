from groq import Groq
from dotenv import load_dotenv
import os
import re

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def summarize_and_extract(document, question=None, history=None):

    if history is None:
        history = []

    if question is None:
        question = (
            "Summarize this document and extract the main keywords."
        )

    messages = [
        {
            "role": "system",
            "content": """
You are a document analysis assistant.

Analyze the document based on what the user asks.

You can:

- Summarize documents
- Extract important keywords
- Explain sections
- Answer questions about the document
- Find important information
- Compare information within the document

Use the conversation history when the user asks a follow-up
question about the document.

Do not invent information that is not present in the document.

Give clear and useful answers.
"""
        }
    ]

    # Add previous conversation
    messages.extend(history)

    # Add document and current request
    messages.append(
        {
            "role": "user",
            "content": f"""
User request:

{question}


Document:

{document}
"""
        }
    )

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=messages,
        temperature=0.3,
        max_tokens=1200
    )

    answer = response.choices[0].message.content

    # Simple keyword extraction
    words = re.findall(
        r"\b[a-zA-Z]{4,}\b",
        document.lower()
    )

    keywords = []

    for word in words:

        if word not in keywords:
            keywords.append(word)

        if len(keywords) == 5:
            break

    return {
        "answer": answer,
        "keywords": keywords
    }