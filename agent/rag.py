import json

def load_knowledge():
    with open("data/knowledge_base.json", "r") as f:
        return json.load(f)

def answer_from_knowledge(query):
    kb = load_knowledge()
    q = query.lower()

    if "basic" in q:
        return f"Basic Plan costs {kb['pricing']['Basic Plan']['price']} and includes {', '.join(kb['pricing']['Basic Plan']['features'])}"

    if "pro" in q:
        return f"Pro Plan costs {kb['pricing']['Pro Plan']['price']} and includes {', '.join(kb['pricing']['Pro Plan']['features'])}"

    if "refund" in q:
        return kb["policies"]["refund"]

    if "support" in q:
        return kb["policies"]["support"]

    return "I can help with pricing, plans, or policies."
