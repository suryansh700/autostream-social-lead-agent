def detect_intent(message: str):
    msg = message.lower()

    # High intent should be checked first
    if any(x in msg for x in ["sign up", "subscribe", "buy", "want to try", "try pro", "get started"]):
        return "high_intent"

    if any(x in msg for x in ["hi", "hello", "hey"]):
        return "greeting"

    if any(x in msg for x in ["price", "pricing", "cost", "plan", "features"]):
        return "product_query"

    return "unknown"
