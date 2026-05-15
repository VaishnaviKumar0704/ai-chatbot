def should_escalate(user_message, answer):
    message = user_message.lower()
    response = answer.lower()

    escalation_words = ["human", "agent", "manager", "complaint", "urgent", "escalate"]

    if any(word in message for word in escalation_words):
        return True

    if "don't have enough information" in response:
        return True

    if "not available in the provided context" in response:
        return True

    return False


def escalation_message():
    return (
        "\n\nThis query may need human support. "
        "I recommend escalating it to the support team for a more accurate resolution."
    )