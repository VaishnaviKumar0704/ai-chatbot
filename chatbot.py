import os

from dotenv import load_dotenv
from groq import Groq

from escalation import escalation_message, should_escalate
from intent_detector import detect_intent
from knowledge_base import search_faqs


load_dotenv()


def get_groq_client(api_key=None):
    final_key = api_key or os.getenv("GROQ_API_KEY")

    if not final_key:
        raise ValueError("Groq API key is missing.")

    return Groq(api_key=final_key)


def generate_answer(user_message, retrieved_context, api_key=None):
    faq_answer = search_faqs(user_message)

    if faq_answer:
        return faq_answer

    intent = detect_intent(user_message)
    client = get_groq_client(api_key)

    prompt = f"""
You are a helpful RAG-based customer support assistant.

User intent: {intent}

Use ONLY the retrieved support context below to answer the user's question.
Do not make up policies, prices, features, or rules.

If the answer is not present in the retrieved context, say:
"I don't have enough information in the uploaded support document."

Retrieved support context:
{retrieved_context}

User question:
{user_message}
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": "You are a polite customer support assistant that answers using retrieved context only."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3
    )

    answer = response.choices[0].message.content

    if should_escalate(user_message, answer):
        answer += escalation_message()

    return answer