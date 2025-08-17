import streamlit as st
import ollama

# App title
st.title("💬 Local Chat with Ollama")
st.write("This app uses Ollama running locally to generate responses.")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages from history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Model selection (you can change this to any model you've pulled)
if "model" not in st.session_state:
    st.session_state.model = "gpt-oss:20b"  # Change if using mistral, phi, etc.

# Sidebar to change model
with st.sidebar:
    st.header("Settings")
    st.session_state.model = st.text_input("Model Name", value=st.session_state.model)
    st.write(f"Using model: `{st.session_state.model}`")

# Chat input
if prompt := st.chat_input("What's on your mind?"):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)

    # Get response from Ollama
    with st.chat_message("assistant"):
        try:
            stream = ollama.chat(
                model=st.session_state.model,
                messages=[
                    {"role": m["role"], "content": m["content"]}
                    for m in st.session_state.messages
                ],
                stream=True,
            )
            response = st.write_stream(stream)  # Stream the response
        except Exception as e:
            st.error(f"Error: {e}")
            response = "Sorry, I couldn't generate a response."

    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": response})