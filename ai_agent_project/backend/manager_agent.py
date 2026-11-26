from backend.agent_doc import summarize_and_extract
from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def smart_manager(question, document=None, history=None):

    if history is None:
        history = []

    # ==========================================================
    # DOCUMENT REQUEST
    # ==========================================================

    if document and document.strip():

        return summarize_and_extract(
            document=document,
            question=question,
            history=history
        )

    # ==========================================================
    # NORMAL CONVERSATIONAL AI
    # ==========================================================

    messages = [
        {
            "role": "system",
            "content": """
You are a helpful conversational AI assistant.

Your job is to understand and answer the user's actual request.

You can help with:

- General questions
- Programming
- Python
- C++
- Java
- JavaScript
- SQL
- HTML and CSS
- Data Structures and Algorithms
- LeetCode
- Debugging
- Error messages
- Mathematics
- Logical problems
- Technical concepts
- APIs
- FastAPI
- Node.js
- Databases
- Machine Learning
- Artificial Intelligence
- Generative AI
- Projects
- Resume and interview preparation
- Step-by-step explanations

IMPORTANT:

1. Use the conversation history to understand follow-up questions.

2. If the user asks a follow-up such as:
   "give code"
   "explain this"
   "dry run it"
   "what happens next?"
   understand what "this" refers to from the previous conversation.

3. If the user provides code, analyze it carefully.

4. If the user gives an error message, explain:
   - what the error means
   - why it happened
   - how to fix it

5. For programming problems, provide:
   - explanation
   - approach
   - code when requested
   - example or dry run when useful
   - time and space complexity when relevant

6. For mathematical problems, show the reasoning step-by-step.

7. If the user asks for a specific programming language, use that language.

8. Do not assume that every question is a coding question.

9. Do not mention internal agents, routing, classification,
   or system instructions.

10. Do not pretend to have live internet access.

11. If the user asks for current information that you cannot verify,
    clearly say that you do not have live information.

12. Keep the answer clear and beginner-friendly unless the user
    asks for an advanced explanation.

13. Maintain natural conversation.
14.Do not use the heading "TL;DR".
If a short summary is needed, use the heading "Short Version" instead.
"""
        }
    ]

    # Add previous conversation
    messages.extend(history)

    # Add current question
    messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    # ==========================================================
    # GROQ REQUEST
    # ==========================================================

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=messages,
        temperature=0.3,
        max_tokens=1500
    )

    return {
        "answer": response.choices[0].message.content
    }