def detect_intent(user_message):
    text = user_message.lower()

    if any(word in text for word in ["hi", "hello", "hey"]):
        return "greeting"

    if any(word in text for word in ["refund", "return", "payment", "billing", "invoice"]):
        return "billing"

    if any(word in text for word in ["error", "bug", "not working", "failed", "issue"]):
        return "technical"

    if any(word in text for word in ["human", "agent", "support team", "escalate"]):
        return "escalation"

    return "general"