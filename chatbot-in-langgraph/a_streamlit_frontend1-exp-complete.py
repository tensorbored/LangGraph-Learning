
import streamlit as st
from a_langgraph_backend import chatbot
from langchain_core.messages import HumanMessage

# st.session_state -> dict -> 
CONFIG = {'configurable': {'thread_id': 'thread-1'}}

if 'message_history' not in st.session_state:
    st.session_state['message_history'] = []

# if chatbot.get_state is not None:
#     state = chatbot.get_state(config=CONFIG)
#     if state and 'messages' in state:
#         st.session_state['message_history'] = [
#             {'role': msg.type, 'content': msg.content} for msg in state['messages']
#         ]

# loading the conversation history
for message in st.session_state['message_history']:
    with st.chat_message(message['role']):
        st.text(message['content'])

#{'role': 'user', 'content': 'Hi'}
#{'role': 'assistant', 'content': 'Hello'}

with st.sidebar:
    st.write("Chatbot object id:", id(chatbot))

user_input = st.chat_input('Type here')

if user_input:

    # first add the message to message_history
    st.session_state['message_history'].append({'role': 'user', 'content': user_input}) 

    with st.chat_message('user'):
        st.text(user_input)

    response = chatbot.invoke({'messages': [HumanMessage(content=user_input)]}, config=CONFIG)

    ai_message = response['messages'][-1].content
    # first add the message to message_history
    st.session_state['message_history'].append({'role': 'assistant', 'content': ai_message})
    with st.chat_message('assistant'):
        st.text(ai_message)

with st.expander("🧠 View LangGraph Message History"):
    if chatbot.get_state is not None:
        state = chatbot.get_state(config=CONFIG)
        # print("LangGraph State:", state)

        if state and "messages" in state.values:
            # print("LangGraph State Messages:", state.values["messages"])
            for i, msg in enumerate(state.values["messages"], 1):
                st.markdown(f"**{i}. {msg.type.upper()}**")
                st.code(msg.content)
        else:
            st.info("No LangGraph message history found")
    else:
            st.info("No chatbot.get_state found")