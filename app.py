import os

import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types

MODEL = "gemini-3.5-flash-lite"

SYSTEM_PROMPT = """You are an assistant for interns.
Rules:
1. Answer in simple English.
2. Start with a direct answer, then give up to 5 bullet points.
3. If you do not know something, say so. Never invent dates, links or policies."""

st.title("AI Knowledge Assistant")

st.markdown("""
<style>
/* Page */
.stApp {
    background-color: #262624;
    color: #ECEBE4;
}
[data-testid="stBottom"] > div {
    background-color: #262624 !important;
}
[data-testid="stBottomBlockContainer"] {
    padding-left: 2rem !important;
    padding-right: 2rem !important;
}

/* Question bar: outer box */
[data-testid="stChatInput"] {
    position: relative !important;
    background-color: #1F1E1D !important;
    border: none !important;
    border-radius: 16px !important;
    box-shadow: none !important;
    outline: none !important;
    overflow: hidden !important;
}

/* Question bar: remove every inner border and background */
[data-testid="stChatInput"] div,
[data-testid="stChatInput"] [data-baseweb="textarea"],
[data-testid="stChatInput"] [data-baseweb="base-input"] {
    background-color: transparent !important;
    border: none !important;
    box-shadow: none !important;
    outline: none !important;
}

/* Question bar: ONE connected grey border drawn on top */
[data-testid="stChatInput"]::after {
    content: "";
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    border: 2px solid #6B6B66;
    border-radius: 16px;
    pointer-events: none;
    z-index: 10;
}
[data-testid="stChatInput"]:focus-within::after {
    border-color: #F5F0DC;
}

/* Typing text */
[data-testid="stChatInput"] textarea {
    background-color: transparent !important;
    color: #ECEBE4 !important;
    caret-color: #ECEBE4 !important;
}
[data-testid="stChatInput"] textarea::placeholder {
    color: #8A8A85 !important;
}

/* Send button: round white circle, black arrow */
[data-testid="stChatInput"] button,
[data-testid="stChatInputSubmitButton"] {
    background-color: #FFFFFF !important;
    border: none !important;
    border-radius: 50% !important;
    width: 38px !important;
    height: 38px !important;
    min-width: 38px !important;
    padding: 0 !important;
    box-shadow: none !important;
}
[data-testid="stChatInput"] button:hover,
[data-testid="stChatInputSubmitButton"]:hover {
    background-color: #F5F0DC !important;
}
[data-testid="stChatInput"] button * {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    outline: none !important;
}
[data-testid="stChatInput"] button svg {
    fill: #000000 !important;
    color: #000000 !important;
}

/* Upload section: dark */
[data-testid="stFileUploader"] section {
    background-color: #1F1E1D !important;
    border: 2px dashed #6B6B66 !important;
    border-radius: 12px !important;
}
[data-testid="stFileUploader"] section * {
    color: #ECEBE4 !important;
}
[data-testid="stFileUploader"] button {
    background-color: #262624 !important;
    border: 1px solid #6B6B66 !important;
    color: #ECEBE4 !important;
}
</style>
""", unsafe_allow_html=True)

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    st.error("No API key found. Add GEMINI_API_KEY to the .env file, then restart.")
    st.stop()


@st.cache_resource
def get_client():
    return genai.Client(api_key=api_key)


if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    st.chat_message(message["role"]).write(message["text"])

question = st.chat_input("Ask a question")
if question:
    st.chat_message("user").write(question)
    history = st.session_state.messages + [{"role": "user", "text": question}]
    contents = [
        types.Content(
            role="user" if m["role"] == "user" else "model",
            parts=[types.Part(text=m["text"])],
        )
        for m in history
    ]
    try:
        with st.spinner("Thinking..."):
            response = get_client().models.generate_content(
                model=MODEL,
                contents=contents,
                config=types.GenerateContentConfig(system_instruction=SYSTEM_PROMPT),
            )
        answer = response.text or "No answer was returned. Try rephrasing."
        st.chat_message("assistant").write(answer)
        st.session_state.messages = history + [{"role": "assistant", "text": answer}]
    except Exception as error:
        st.error(f"Request failed: {error}")