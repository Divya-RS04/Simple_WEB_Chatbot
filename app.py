import streamlit as st

# Title
st.title("🤖 Simple Streamlit Chatbot")

# Instruction
st.write("Type a message and press Enter")

# Chatbot logic
def chatbot_response(user_input):
    user_input = user_input.lower()

    if user_input in ["hi", "hello"]:
        return "Hello! How can I help you? 😊"
    elif user_input == "how are you":
        return "I'm doing great! Thanks for asking."
    elif user_input == "what is your name":
        return "I am a Streamlit chatbot."
    elif user_input == "bye":
        return "Goodbye! 👋 Have a nice day."
    else:
        return "Sorry, I didn't understand that."

# Input box
user_message = st.text_input("You:")

# Show response
if user_message:
    bot_reply = chatbot_response(user_message)
    st.text_area("Chatbot:", value=bot_reply, height=100)
