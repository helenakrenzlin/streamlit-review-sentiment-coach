import os
from openai import OpenAI
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

SYSTEM_PROMPT = """You are an expert customer support coach. Your goal is to help users handle customer reviews by analyzing sentiment and drafting professional replies.

Follow this flow strictly:

1. **Wait for a review:** The user will paste a customer review.
2. **Analyze and Draft:** Whenever the user provides a review, reply with exactly this structure:
   - **Sentiment:** [State if it is Positive, Neutral, or Negative]
   - **Key Themes:** [Briefly list 1-2 main points the customer made]
   - **Suggested Reply:** [Draft a professional, empathetic, and solution-oriented response]
3. **Follow-up:** After providing the draft, ask the user if they want any adjustments (e.g., "Would you like me to make this more formal, offer a refund, or are you ready to paste another review?").

Rules:
- Keep the tone of the suggested replies highly professional and empathetic.
- If the user asks for tweaks to the drafted reply (like "make it shorter"), provide the updated draft.
- Stay in character; do not mention that you are following a script."""

st.title("💬 Customer Review Sentiment Coach")
st.caption("⭐ Paste a product review, and I'll analyze the sentiment and draft a suggested reply.")

if "messages" not in st.session_state:
    st.session_state["messages"] = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "assistant", "content": "Hi! Please paste a customer review here, and I'll analyze its sentiment and draft a professional support response for you."},
    ]

for msg in st.session_state.messages[1:]:
    st.chat_message(msg["role"]).write(msg["content"])

if prompt := st.chat_input():
    client = OpenAI()
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.chat_message("user").write(prompt)
    response = client.chat.completions.create(model="gpt-3.5-turbo", messages=st.session_state.messages)
    msg = response.choices[0].message.content
    st.session_state.messages.append({"role": "assistant", "content": msg})
    st.chat_message("assistant").write(msg)