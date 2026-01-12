"""
AutoStream Conversation Graph
Author: Suryansh Singh
"""

from langgraph.graph import StateGraph
from agent.intents import detect_intent
from agent.rag import answer_from_knowledge
from agent.tools import mock_lead_capture
from agent.memory import AgentState


def conversation_handler(state: AgentState):
    user_msg = state["messages"][-1]

    # If we are collecting form data, do not re-detect intent
    if state.get("stage"):
        intent = "high_intent"
    else:
        intent = detect_intent(user_msg)

    state["intent"] = intent

    if intent == "greeting":
        reply = "Hello! 👋 I can help you with AutoStream pricing or plans."

    elif intent == "product_query":
        reply = answer_from_knowledge(user_msg)

    elif intent == "high_intent":

        if not state.get("name"):
            state["stage"] = "collect_name"
            reply = "Great! 😊 May I know your name?"

        elif not state.get("email"):
            state["stage"] = "collect_email"
            reply = "Thanks! Please share your email."

        elif not state.get("platform"):
            state["stage"] = "collect_platform"
            reply = "Which creator platform do you use? (YouTube, Instagram, etc.)"

        else:
            mock_lead_capture(
                state["name"],
                state["email"],
                state["platform"]
            )
            reply = "🎉 You’re all set! Our team will contact you soon."

    else:
        reply = "Could you please clarify?"

    state["messages"].append(reply)
    return state


def build_graph():
    graph = StateGraph(AgentState)
    graph.add_node("chatbot", conversation_handler)
    graph.set_entry_point("chatbot")
    graph.set_finish_point("chatbot")
    return graph.compile()
