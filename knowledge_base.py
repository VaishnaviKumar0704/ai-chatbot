import json
from pathlib import Path


FAQ_PATH = Path("data/faqs.json")


def load_faqs():
    if not FAQ_PATH.exists():
        return []

    with open(FAQ_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def search_faqs(user_message):
    faqs = load_faqs()
    user_text = user_message.lower()

    for item in faqs:
        question = item["question"].lower()

        if question in user_text or user_text in question:
            return item["answer"]

    return None