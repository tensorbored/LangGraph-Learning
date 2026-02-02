# frontend.py
import streamlit as st
from a_langgraph_backend import chatbot
from langchain_core.messages import HumanMessage

# --------------- Configuration ----------------
CONFIG = {'configurable': {'thread_id': 'thread-1'}}

# --------------- Utility ----------------
def map_role(msg_type: str) -> str:
    """
    Map LangChain message type to Streamlit chat roles.
    """
    if msg_type == "human":
        return "user"
    elif msg_type in ("ai", "tool", "function"):
        return "assistant"
    elif msg_type == "system":
        return "system"  # optional: we can skip displaying these
    else:
        return "assistant"  # fallback

# --------------- Initialize UI state ----------------
if "message_history" not in st.session_state:
    thread_id = CONFIG["configurable"]["thread_id"]
    
    # Load backend memory safely
    try:
        state = chatbot.checkpointer.load(thread_id)
        messages = state["messages"] if state else []
    except AttributeError:
        # fallback if no checkpointer method available
        messages = []

    st.session_state["message_history"] = [
        {"role": map_role(msg.type), "content": msg.content}
        for msg in messages
    ]

# --------------- Render existing messages ----------------
for message in st.session_state["message_history"]:
    role = message["role"]
    
    if role == "system":
        continue  # skip system messages in UI
    
    if role == "assistant":
        with st.chat_message("assistant"):
            st.text(message["content"])
    elif role == "user":
        with st.chat_message("user"):
            st.text(message["content"])

# --------------- Handle user input ----------------
user_input = st.chat_input("Type here")

if user_input:
    # Display user message immediately
    with st.chat_message("user"):
        st.text(user_input)

    # Send message to LangGraph / LLM
    response = chatbot.invoke({'messages': [HumanMessage(content=user_input)]}, config=CONFIG)
    messages = response.get('messages', [])

    # Safely rebuild UI history from backend memory
    st.session_state["message_history"] = [
        {"role": map_role(msg.type), "content": msg.content}
        for msg in messages
    ]

    # Display last assistant message if exists
    if messages:
        last_ai = messages[-1]
        if map_role(last_ai.type) == "assistant":
            with st.chat_message("assistant"):
                st.text(last_ai.content)
