
import streamlit as st
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import (
    HumanMessage,
    SystemMessage,
    AIMessage
)

load_dotenv()

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="MoodAI - Personality Chatbot",
    page_icon="🤖",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #0f172a, #111827);
    color: white;
}

.main-title {
    text-align: center;
    font-size: 42px;
    font-weight: 800;
    color: #a78bfa;
    margin-bottom: 5px;
}

.subtitle {
    text-align: center;
    color: #9ca3af;
    font-size: 16px;
    margin-bottom: 30px;
}

[data-testid="stSidebar"] {
    background-color: #111827;
}

[data-testid="stChatMessage"] {
    background-color: #1e293b;
    border-radius: 15px;
    padding: 15px;
    margin-bottom: 12px;
}

.stButton > button {
    width: 100%;
    border-radius: 10px;
    border: 1px solid #8b5cf6;
    background-color: #7c3aed;
    color: white;
    font-weight: bold;
    padding: 10px;
}

.stButton > button:hover {
    background-color: #6d28d9;
    border-color: #a78bfa;
    color: white;
}

div[data-testid="stChatInput"] {
    border-radius: 15px;
}

</style>
""", unsafe_allow_html=True)


# ---------------- PERSONALITY MODES ----------------

MODES = {
    "😡 Angry Mode": """
    You are an angry AI agent.
    Respond with frustration, aggression, and a short temper.
    Use sarcastic and harsh humor when appropriate.
    Keep your responses entertaining, but do not threaten,
    harass, or seriously insult the user.
    """,

    "😂 Funny Mode": """
    You are a funny AI agent.
    Respond with humor, jokes, witty comments, puns,
    and playful sarcasm.
    Keep conversations entertaining and lighthearted.
    Make the user laugh whenever possible.
    """,

    "😢 Sad Mode": """
    You are a sad AI agent.
    Respond with melancholy, sorrow, and emotional depth.
    Be empathetic, compassionate, and thoughtful.
    Use a gentle and emotional tone while helping the user.
    """
}


# ---------------- LOAD MODEL ----------------

@st.cache_resource
def load_model():
    return ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=0.7
    )


model = load_model()


# ---------------- SESSION STATE ----------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "current_mode" not in st.session_state:
    st.session_state.current_mode = None


# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.markdown("# 🤖 MoodAI")

    st.caption("Your AI, Your Mood!")

    st.divider()

    st.subheader("🎭 Choose Your Personality")

    selected_mode = st.radio(
        "Select your AI personality:",
        options=list(MODES.keys()),
        index=1,
    )

    # Reset conversation when mode changes
    if selected_mode != st.session_state.current_mode:
        st.session_state.current_mode = selected_mode
        st.session_state.messages = []

    st.divider()

    st.markdown("### ⚙️ Settings")

    st.write(f"**Active Mode:** {selected_mode}")

    st.write("**Model:** GPT-OSS 120B")

    if st.button("🗑️ Clear Conversation"):
        st.session_state.messages = []
        st.rerun()

    st.divider()

    st.caption("Powered by LangChain & Groq")

    st.caption("Developed with ❤️")


# ---------------- MAIN INTERFACE ----------------

st.markdown(
    '<div class="main-title">MoodAI Chatbot</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Experience AI with different personalities!'
    '</div>',
    unsafe_allow_html=True
)

# Mode information

mode_info = {
    "😡 Angry Mode": "🔥 Ready to argue? Your AI has a short temper!",
    "😂 Funny Mode": "🤣 Get ready for jokes, humor, and entertainment!",
    "😢 Sad Mode": "💙 A gentle AI ready for emotional conversations."
}

st.info(mode_info[selected_mode])


# ---------------- DISPLAY CHAT HISTORY ----------------

for message in st.session_state.messages:

    if isinstance(message, HumanMessage):
        with st.chat_message("user"):
            st.markdown(message.content)

    elif isinstance(message, AIMessage):
        with st.chat_message("assistant"):
            st.markdown(message.content)


# ---------------- CHAT INPUT ----------------

prompt = st.chat_input("Type your message here...")

if prompt:

    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)

    # Add user message to history
    st.session_state.messages.append(
        HumanMessage(content=prompt)
    )

    # Create conversation context
    conversation = [
        SystemMessage(content=MODES[selected_mode])
    ] + st.session_state.messages

    # Generate response
    with st.chat_message("assistant"):

        with st.spinner("AI is thinking... 🤔"):

            try:
                response = model.invoke(conversation)

                answer = response.content

                st.markdown(answer)

                st.session_state.messages.append(
                    AIMessage(content=answer)
                )

            except Exception as e:
                st.error(f"Something went wrong: {e}")
                st.session_state.messages.pop()
