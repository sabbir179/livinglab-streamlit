import os
import streamlit as st

st.set_page_config(page_title="LivingLab Chatbot", page_icon="💬", layout="wide")

st.title("💬 LivingLab Chatbot")
st.caption("UI ready. Bedrock connection can be enabled when available.")

# --- Settings (for later) ---
st.sidebar.header("⚙️ Connection")
use_bedrock = st.sidebar.toggle("Use AWS Bedrock", value=False)

region = st.sidebar.text_input("AWS Region", value=os.getenv("AWS_REGION", "us-west-2"))
model_id = st.sidebar.text_input("Model ID", value=os.getenv("BEDROCK_MODEL_ID", ""))
st.sidebar.markdown("---")
if st.sidebar.button("🧹 Clear chat"):
    st.session_state.messages = []
    st.rerun()

# --- Placeholder Bedrock function (your teammate will implement) ---
def call_bedrock(user_text: str, region_name: str, model: str) -> str:
    # TODO (teammate): implement Bedrock call here and return response text
    return "✅ Bedrock is OFF right now. This is a placeholder response."

# --- Chat state ---
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hi! I’m the LivingLab assistant. How can I help?"}
    ]

# --- Display existing chat ---
for m in st.session_state.messages:
    with st.chat_message(m["role"]):
        st.write(m["content"])

# --- Input box ---
user_input = st.chat_input("Type your message...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.write(user_input)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            if use_bedrock:
                reply = call_bedrock(user_input, region, model_id)
            else:
                reply = "🤖 (UI only) Thanks! Bedrock will be connected soon."
            st.write(reply)

    st.session_state.messages.append({"role": "assistant", "content": reply})
