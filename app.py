"""
AutoStream AI Agent
Author: Suryansh Singh
"""

from agent.graph import build_graph

graph = build_graph()

state = {
    "messages": [],
    "intent": None,
    "stage": None,
    "name": None,
    "email": None,
    "platform": None
}

print("🤖 AutoStream AI Agent (type 'exit' to quit)\n")

while True:
    user_input = input("You: ").strip()

    if user_input.lower() == "exit":
        print("👋 Exiting agent. Goodbye!")
        break

    # ===== HANDLE FORM INPUT =====
    if state.get("stage") == "collect_name":
        state["name"] = user_input
        state["stage"] = "collect_email"
        state = graph.invoke(state)
        print("Agent:", state["messages"][-1])
        continue

    if state.get("stage") == "collect_email":
        state["email"] = user_input
        state["stage"] = "collect_platform"
        state = graph.invoke(state)
        print("Agent:", state["messages"][-1])
        continue

    if state.get("stage") == "collect_platform":
        state["platform"] = user_input

        # ✅ FINALIZE LEAD HERE
        from agent.tools import mock_lead_capture
        mock_lead_capture(
            state["name"],
            state["email"],
            state["platform"]
        )

        print("Agent: 🎉 You’re all set! Our team will contact you soon.")
        break  # 🔥 END CONVERSATION

    # ===== NORMAL CHAT FLOW =====
    state["messages"].append(user_input)
    state = graph.invoke(state)
    print("Agent:", state["messages"][-1])