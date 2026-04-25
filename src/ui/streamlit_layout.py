import streamlit as st
from src.core.conversation_manager import ConversationManager

manager = ConversationManager()

def render_chat():
    st.title("3D Printing AI Assistant")
    st.write("Ask me anything about 3D printing!")

    user_input = st.text_input("Your question:")
    if st.button("Ask"):
        if user_input:
            response = manager.get_response(user_input)
            st.write(f"AI Assistant: {response}")
        else:
            st.warning("Please enter a question before asking.")